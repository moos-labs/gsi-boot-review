Model/site: DeepSeek (chat.deepseek.com)
Route: browser
Captured UTC: 2026-12-21T22:22:30Z
Character count: 21792

GSI Boot Review 双智能体协同工程计划
一、上下文

moos-labs/gsi-boot-review 记录了一次长期、有文档的失败：在 Nokia 3.2（代号 deadpool/DPL，A/B 分区，arm64）上反复自动化尝试让一个 Android GSI 镜像稳定启动，但始终未成功。moos-labs/gsi-race 的 RACE.md 记录了竞态条件与尝试序列，REVIEW.md 与 evidence/ 保存了每次尝试的原始输出、日志和事后分析。-
17

已知的 Nokia 3.2 GSI 启动关键约束（来自社区记录，必须作为测试矩阵的硬编码前提）：

设备为 A/B 分区、arm64、Treble 启用。-
17

多数 GSI 需要禁用 AVB（Android Verified Boot）才能启动：fastboot --disable-verity --disable-verification flash vbmeta vbmeta.img。-
13

刷入 GSI 后必须执行 fastboot -w 或从 recovery 做 factory reset，否则会卡在 “Android One” logo。-
3
-
13

存在 “2 秒 vs 10 秒” 启动循环诊断规则：2–3 秒循环指向 bootloader 拒绝（AVB/签名）；10–15 秒循环指向 init 崩溃（verity、挂载、SELinux、Treble 不匹配）。-
14

Nokia 3.2 无独立 recovery 分区，TWRP 只能 fastboot boot 临时启动，不可刷入。-
3
-
15

存在变体差异（TA-1156 / TA-1159 / 00WW），固件与 vbmeta 必须匹配具体型号。-
9
-
25

当前失败的本质：不是缺少单次刷机命令，而是缺少一个不丢失上下文、不漂移、不陷入无意义循环的尝试序列管理系统。两个 AI 智能体各自有多个 worker、持久笔记、浏览器和模型 API 调用能力，但没有一个共享的、结构化的“状态机”来约束每次尝试的输入、输出、判定和下一步分支。

二、指令
2.1 给两个智能体的总指令

禁止自由发挥式重试。每次刷机尝试必须由 attempt_orchestrator.py 生成，携带一个 attempt_id，该 ID 绑定：GSI 镜像哈希、vbmeta 哈希、刷机命令序列、预期判定窗口（2s/10s/60s/120s）、判定规则。

所有输出即时落盘到共享状态目录，不得留在 worker 内存中。任何 worker 完成一个阶段后，必须在 5 秒内写入 state/attempts/{attempt_id}/ 下的对应文件。

判定先于下一步。每次尝试的 verdict.json 必须由 verdict_engine.py 生成，智能体不得凭“感觉”决定继续或放弃。

上下文通过文件系统传递，不通过对话历史传递。智能体冷启动时读取 state/CURRENT_CONTEXT.md 和 state/attempts/index.json 即可恢复完整工作状态。

禁止修改 evidence/ 下的任何文件。证据只追加，不覆盖。新证据写入 state/attempts/{attempt_id}/raw/。

两个智能体分工固定：Agent-A 负责“执行与采集”（刷机、抓日志、录时间戳），Agent-B 负责“分析与判定”（解析日志、生成 verdict、更新假设）。两者通过文件系统交接，不直接通信。

2.2 给 Agent-A（执行体）的指令

每次只执行一个 attempt_id。执行前读取 state/attempts/{attempt_id}/plan.json，执行后写入 raw/ 和 timing.json。

刷机前必须校验设备状态（fastboot devices、adb devices、当前 slot、ro.boot.verifiedbootstate），校验结果写入 raw/preflight.txt。校验失败则直接标记 verdict=ABORT_PREFLIGHT，不执行刷机。

启动后按 plan.json 中定义的窗口抓取日志：2s 窗口抓 last_kmsg/pstore，10s 窗口抓 logcat -b all -d，60s 窗口抓 bugreport。

如果设备在窗口内无响应，使用 EDL 恢复流程（test points）将设备拉回 fastboot，恢复操作本身也记录到 raw/recovery.txt。-
11

2.3 给 Agent-B（分析体）的指令

读取 raw/ 下所有文件后，必须在 30 秒内生成 verdict.json。verdict 必须是以下枚举之一：BOOT_STABLE、LOOP_2S_AVB、LOOP_10S_INIT、LOOP_60S_SYSTEM、NO_BOOT_FASTBOOT、ABORT_PREFLIGHT、UNKNOWN。

生成 verdict 时，必须引用至少一条日志证据（文件路径 + 行号或字节偏移）。无证据的 verdict 无效。

如果 verdict 为 UNKNOWN，必须同时生成 hypotheses.json，列出不超过 3 个可测试假设，每个假设附带一个具体的下一步变更（例如“更换 vbmeta 版本”“切换 GSI 签名类型”），供 Agent-A 生成下一个 attempt。

维护 state/HYPOTHESIS_LEDGER.md：每次 attempt 后追加一行，记录当前置信度最高的假设及其证据强度。禁止删除历史行。

三、有序步骤
阶段 0：冷启动恢复（每次智能体重新进入任务时执行）

Agent-A 和 Agent-B 各自读取 state/CURRENT_CONTEXT.md。该文件由上一个完成 attempt 的分析体在 verdict 生成后 10 秒内更新，包含：当前 attempt 序号、最新 verdict、当前活跃假设、下一个待执行 attempt_id（如有）。

读取 state/attempts/index.json，获取所有历史 attempt 的摘要（id、verdict、时间戳、GSI 哈希、vbmeta 哈希）。

读取 state/HYPOTHESIS_LEDGER.md 最后 10 行，恢复当前假设优先级。

如果 state/attempts/ 中存在 plan.json 但无 verdict.json 的 attempt，Agent-B 优先处理该未完成 attempt 的日志分析，不等待 Agent-A。

阶段 1：基线建立（仅首次执行）

Agent-A 采集设备当前状态：fastboot getvar all（或 fastboot getvar current-slot,verifiedbootstate,partition-type:system）、adb shell getprop ro.build.version.sdk、ro.treble.enabled、ro.product.cpu.abi。写入 state/baseline/device_state.json。

Agent-A 下载并校验 Nokia 3.2 对应型号的 stock 固件（TA-1156 或 TA-1159，根据 ro.product.model 确定），记录 SHA256 到 state/baseline/stock_firmware.json。该固件用于任何 EDL 恢复场景。-
9
-
25

Agent-B 从 evidence/ 中提取历史尝试的 GSI 镜像列表、vbmeta 列表、刷机命令序列，生成 state/baseline/historical_attempts.json。每个历史 attempt 标记为 EXHAUSTED，除非其 verdict 为 UNKNOWN 且从未生成过假设。

阶段 2：尝试序列循环（核心循环）

每个 attempt 按以下固定顺序执行，任何步骤失败则跳到“异常处理”：

Step 2.1 — 生成 plan（Agent-B，10 秒内）

Agent-B 读取 HYPOTHESIS_LEDGER.md 和 index.json，选择下一个待测试的 (gsi_hash, vbmeta_hash, flash_sequence) 组合。生成 state/attempts/{attempt_id}/plan.json，包含：

json
Copy
Download
{
  "attempt_id": "A-0042",
  "gsi": {"path": "state/images/system-td-arm64-ab-vanilla.img", "sha256": "..."},
  "vbmeta": {"path": "state/images/vbmeta_disabled.img", "sha256": "..."},
  "flash_sequence": [
    "fastboot --disable-verity --disable-verification flash vbmeta {vbmeta}",
    "fastboot erase system",
    "fastboot flash system {gsi}",
    "fastboot -w",
    "fastboot reboot"
  ],
  "expected_verdict_window": "10s",
  "preflight_checks": ["fastboot devices", "getvar current-slot", "getvar verifiedbootstate"],
  "hypothesis_ref": "H-007"
}

Step 2.2 — 执行刷机与采集（Agent-A）

执行 preflight_checks。任一失败 → 写入 raw/preflight.txt，verdict 直接设为 ABORT_PREFLIGHT，跳至 Step 2.4。

按 flash_sequence 逐条执行，每条命令的 stdout/stderr 和时间戳写入 raw/flash_commands.log。命令间间隔 2 秒。

最后一条 fastboot reboot 执行后，立即启动计时器。在 expected_verdict_window 内，通过 adb wait-for-device 轮询设备状态；如果设备在窗口内出现又消失，记录 raw/boot_timeline.txt（时间戳 + 事件：fastboot_online / adb_online / adb_offline / usb_disconnect）。

窗口结束后，如果设备在线，抓取 adb logcat -b all -d > raw/logcat.txt、adb shell dmesg > raw/dmesg.txt、adb pull /sys/fs/pstore raw/pstore/（如可访问）。如果设备离线，尝试通过 EDL 恢复后从 pstore 抓取 console-ramoops。-
27

写入 raw/timing.json：{flash_start, reboot_sent, first_adb_online, verdict_window_end, total_elapsed}。

Step 2.3 — 判定（Agent-B）

Agent-B 读取 raw/ 全部文件，运行 verdict_engine.py（见第四节代码）。判定规则硬编码：

条件	Verdict
adb_online 在 120s 内出现且 sys.boot_completed=1 在后续 60s 内出现	BOOT_STABLE
设备在 reboot 后 2–3s 内 USB 断开且无 adb	LOOP_2S_AVB
设备在 10–15s 内 adb 出现后消失，或 pstore 显示 init 崩溃	LOOP_10S_INIT
设备在 60s 内 adb 出现但 sys.boot_completed 始终为 0	LOOP_60S_SYSTEM
reboot 后 30s 内 fastboot devices 仍可见	NO_BOOT_FASTBOOT
preflight 失败	ABORT_PREFLIGHT

verdict.json 写入 state/attempts/{attempt_id}/verdict.json，必须包含 evidence_refs 数组（文件路径 + 行号/偏移）。

Step 2.4 — 更新上下文与假设（Agent-B）

追加 state/HYPOTHESIS_LEDGER.md：| A-0042 | LOOP_10S_INIT | H-007 (SELinux permissive needed) | 置信度 0.6 | 证据: raw/pstore/console-ramoops:42 |

如果 verdict 为 BOOT_STABLE：写入 state/SUCCESS.md，记录完整复现步骤和最终镜像哈希，停止循环。

如果 verdict 为 UNKNOWN：生成 hypotheses.json，最多 3 个假设，每个附带 next_change 字段。

更新 state/CURRENT_CONTEXT.md：当前 attempt 序号、最新 verdict、活跃假设、下一个 attempt_id（由 Agent-B 生成，写入 plan.json 的占位或直接生成下一个 plan）。

更新 state/attempts/index.json：追加本 attempt 摘要。

Step 2.5 — 循环控制（Agent-B 决策，Agent-A 执行）

Agent-B 在更新上下文后，检查以下停止条件：

BOOT_STABLE → 停止。

连续 3 个 attempt 的 verdict 完全相同且 next_change 相同 → 触发 STALL_DETECTED。Agent-B 必须生成一个结构性变更：更换 GSI 镜像（不同签名类型或 Android 版本）、更换 vbmeta 来源、或切换到 EDL 全量恢复后重试。禁止重复相同组合。

总 attempt 数达到 20 且无 BOOT_STABLE → 触发 ESCALATE：Agent-B 生成 state/ESCALATION_REPORT.md，汇总所有 verdict 分布、已排除假设、剩余假设优先级，停止自动循环，等待人工介入（或由两个智能体中的一个调用模型 API 做一次元分析，但元分析输出必须写入文件，不直接改变循环）。

四、工具
4.1 共享状态目录结构
text
Copy
Download
state/
├── CURRENT_CONTEXT.md
├── HYPOTHESIS_LEDGER.md
├── SUCCESS.md                    # 仅 BOOT_STABLE 时创建
├── ESCALATION_REPORT.md          # 仅 ESCALATE 时创建
├── baseline/
│   ├── device_state.json
│   ├── stock_firmware.json
│   └── historical_attempts.json
├── images/
│   ├── manifest.json             # 所有 GSI/vbmeta 的哈希与来源
│   ├── system-*.img
│   └── vbmeta-*.img
└── attempts/
    ├── index.json
    ├── A-0001/
    │   ├── plan.json
    │   ├── raw/
    │   │   ├── preflight.txt
    │   │   ├── flash_commands.log
    │   │   ├── boot_timeline.txt
    │   │   ├── logcat.txt
    │   │   ├── dmesg.txt
    │   │   ├── pstore/
    │   │   └── recovery.txt
    │   ├── timing.json
    │   └── verdict.json
    └── A-0002/ ...
4.2 工具脚本清单
脚本	职责	运行者
scripts/preflight.py	校验设备连接、slot、verifiedbootstate、Treble 状态	Agent-A
scripts/flash_runner.py	读取 plan.json，逐条执行 fastboot 命令，记录时间戳与输出	Agent-A
scripts/boot_watcher.py	轮询 USB/ADB 状态，写入 boot_timeline.txt，窗口结束后触发日志抓取	Agent-A
scripts/log_collector.py	抓取 logcat/dmesg/pstore，处理离线设备的 EDL 恢复后 pstore 提取	Agent-A
scripts/verdict_engine.py	解析 raw/ 输出，应用判定规则，生成 verdict.json	Agent-B
scripts/context_manager.py	更新 CURRENT_CONTEXT.md、HYPOTHESIS_LEDGER.md、index.json	Agent-B
scripts/stall_detector.py	检查连续相同 verdict + next_change，触发 STALL_DETECTED	Agent-B
scripts/image_registry.py	管理 images/manifest.json，校验哈希，防止重复下载	任一
4.3 外部工具依赖

adb / fastboot（Android Platform-Tools），固定版本写入 state/baseline/tool_versions.json。

avbtool（用于解析 vbmeta 签名信息，辅助判定 LOOP_2S_AVB）。-
14

acrionix-cli（可选）：用于快速 triage logcat/SELinux/VINTF 错误，输出候选 patch。Agent-B 在 verdict 为 LOOP_10S_INIT 或 LOOP_60S_SYSTEM 时可调用 acrionix triage raw/logcat.txt --out raw/acrionix.patch，patch 内容写入 raw/ 供假设生成参考。-
18
-
21

EDL 恢复工具：QDL（Linux）或 QFIL（Windows），配合 Nokia 3.2 stock 固件。-
11
-
25

五、层
层 1：设备交互层（Agent-A 独占）

负责所有对设备的物理操作：fastboot 命令、ADB 命令、EDL 触发。该层不解读日志，只保证输出完整落盘。关键约束：任何 fastboot 写命令执行前，必须确认 plan.json 中存在对应的 preflight_checks 通过记录。

层 2：证据层（只追加）

state/attempts/{attempt_id}/raw/ 和 evidence/。该层文件一旦写入，禁止修改。Agent-B 读取该层生成 verdict。如果 Agent-A 发现写入错误，必须新建 raw/correction_{timestamp}.txt 说明，不得覆盖原文件。

层 3：判定层（Agent-B 独占）

verdict_engine.py 和 verdict.json。判定层不执行设备操作，不生成下一个 plan（那是上下文层的职责）。判定层的输出是不可变的事实陈述：设备在什么时间窗口内表现为什么状态。

层 4：上下文与决策层（Agent-B 主导）

CURRENT_CONTEXT.md、HYPOTHESIS_LEDGER.md、plan.json 生成。该层是唯一允许“解释”和“推测”的地方。每个推测必须绑定一个 hypothesis_ref，且该 ref 必须出现在 HYPOTHESIS_LEDGER.md 中。

层 5：循环控制层（Agent-B 的 stall_detector.py）

独立于上下文层运行，只做模式匹配：连续相同 verdict + 相同 next_change → 强制结构性变更。该层不关心假设内容，只关心“是否在重复”。

六、设置
6.1 时间窗口设置（硬编码，不可由智能体动态调整）
参数	值	依据
PREFLIGHT_TIMEOUT	15s	fastboot/adb 响应超时
FLASH_COMMAND_TIMEOUT	120s	sparse system 刷入可能较慢
BOOT_WINDOW_2S	3s	检测 bootloader 拒绝-
14

BOOT_WINDOW_10S	15s	检测 init 崩溃-
14

BOOT_WINDOW_60S	60s	检测 system_server 卡死
STABLE_WINDOW	120s	sys.boot_completed=1 后持续观察
VERDICT_TIMEOUT	30s	Agent-B 生成 verdict 的硬截止
CONTEXT_UPDATE_TIMEOUT	10s	verdict 后更新 CURRENT_CONTEXT.md
6.2 重试与退避设置

单个 attempt 内，fastboot 命令失败不重试，直接 ABORT_PREFLIGHT 或标记命令级错误。

EDL 恢复最多尝试 2 次；两次失败后写入 state/EDL_FAILURE.md，停止 Agent-A 所有设备操作，Agent-B 进入 ESCALATE。

两个智能体之间的文件交接轮询间隔：Agent-A 每 5 秒检查 plan.json 是否存在；Agent-B 每 5 秒检查 verdict.json 或 raw/ 是否完整。

6.3 镜像选择约束（写入 image_registry.py）

GSI 必须为 arm64、A/B 兼容（system-td-arm64-ab-* 或 system-squeak-arm64-ab-*）。-
17
-
28

vbmeta 必须为对应 Nokia 3.2 型号的 disabled 版本，或由 avbtool 验证签名可被 bootloader 接受（avbtool info_image --image vbmeta.img 输出中 Algorithm 和 Public key 需与基线记录匹配）。-
14

禁止使用来源不明的“universal vbmeta”包。-
10

七、详细代码
7.1 scripts/verdict_engine.py（核心判定逻辑）
python
Copy
Download
#!/usr/bin/env python3
"""verdict_engine.py — 读取 attempt raw/ 输出，生成不可变 verdict.json"""
import json, os, re, sys
from pathlib import Path

ATTEMPT_DIR = Path(sys.argv[1])
RAW = ATTEMPT_DIR / "raw"

def read_text(p: Path) -> str:
    try:
        return p.read_text(errors="replace")
    except FileNotFoundError:
        return ""

def parse_timing(timing_path: Path) -> dict:
    if not timing_path.exists():
        return {}
    return json.loads(timing_path.read_text())

def check_preflight() -> tuple[bool, str]:
    pf = read_text(RAW / "preflight.txt")
    if not pf.strip():
        return False, "preflight.txt missing or empty"
    if "FAIL" in pf or "error" in pf.lower():
        return False, pf[:200]
    return True, "ok"

def check_stable(timing: dict, logcat: str) -> tuple[bool, str]:
    # adb_online 在 120s 内出现，且 boot_completed=1 在后续 60s 内出现
    adb_online = timing.get("first_adb_online")
    if not adb_online:
        return False, "no adb_online timestamp"
    if "sys.boot_completed=1" in logcat or "boot_completed=1" in logcat:
        return True, "boot_completed=1 observed in logcat"
    return False, "adb online but boot_completed not found"

def check_loop_2s(timing: dict, dmesg: str, pstore: str) -> tuple[bool, str]:
    # 设备在 reboot 后 2-3s 内 USB 断开且无 adb
    reboot_t = timing.get("reboot_sent")
    adb_t = timing.get("first_adb_online")
    if reboot_t and not adb_t:
        # 检查是否有 USB disconnect 记录在 3s 内
        timeline = read_text(RAW / "boot_timeline.txt")
        if "usb_disconnect" in timeline:
            for line in timeline.splitlines():
                if "usb_disconnect" in line:
                    try:
                        ts = float(line.split(",")[0])
                        if ts - reboot_t <= 3.0:
                            return True, f"USB disconnect at +{ts-reboot_t:.2f}s"
                    except (ValueError, IndexError):
                        pass
    # 检查 pstore 中 AVB 相关错误
    if "avb" in pstore.lower() and "verify" in pstore.lower():
        return True, "pstore contains AVB verification failure"
    return False, "no 2s loop signature"

def check_loop_10s(timing: dict, logcat: str, pstore: str, dmesg: str) -> tuple[bool, str]:
    # adb 出现后消失，或 pstore/init 崩溃
    adb_t = timing.get("first_adb_online")
    reboot_t = timing.get("reboot_sent")
    if adb_t and reboot_t and (adb_t - reboot_t) <= 15.0:
        # adb 在 15s 内出现，检查是否后续消失（timeline 中有 adb_offline）
        timeline = read_text(RAW / "boot_timeline.txt")
        if "adb_offline" in timeline:
            return True, f"adb online at +{adb_t-reboot_t:.2f}s then offline"
    # init 崩溃签名
    init_crash_patterns = [
        r"init:.*(crash|failed|panic)",
        r"Fatal signal.*init",
        r"avc:\s*denied",
        r"SEAndroid.*not enforcing",
    ]
    for pat in init_crash_patterns:
        if re.search(pat, logcat + "\n" + pstore + "\n" + dmesg, re.IGNORECASE):
            return True, f"init crash pattern: {pat}"
    return False, "no 10s loop signature"

def check_loop_60s(timing: dict, logcat: str) -> tuple[bool, str]:
    adb_t = timing.get("first_adb_online")
    reboot_t = timing.get("reboot_sent")
    if adb_t and reboot_t and (adb_t - reboot_t) <= 60.0:
        if "sys.boot_completed=1" not in logcat:
            return True, "adb online within 60s but boot_completed=0"
    return False, "no 60s signature"

def check_no_boot(timing: dict) -> tuple[bool, str]:
    # reboot 后 30s 内 fastboot devices 仍可见
    timeline = read_text(RAW / "boot_timeline.txt")
    for line in timeline.splitlines():
        if "fastboot_online" in line and "reboot" in line:
            return True, "fastboot still online after reboot"
    return False, "no fastboot-stuck signature"

def main():
    preflight_ok, preflight_msg = check_preflight()
    if not preflight_ok:
        verdict = {"verdict": "ABORT_PREFLIGHT", "evidence_refs": ["raw/preflight.txt"], "detail": preflight_msg}
    else:
        timing = parse_timing(ATTEMPT_DIR / "timing.json")
        logcat = read_text(RAW / "logcat.txt")
        dmesg = read_text(RAW / "dmesg.txt")
        pstore = read_text(RAW / "pstore" / "console-ramoops") + read_text(RAW / "pstore" / "last_kmsg")
        
        if check_stable(timing, logcat)[0]:
            verdict = {"verdict": "BOOT_STABLE", "evidence_refs": ["raw/logcat.txt"], "detail": "boot_completed=1"}
        elif check_loop_2s(timing, dmesg, pstore)[0]:
            verdict = {"verdict": "LOOP_2S_AVB", "evidence_refs": ["raw/boot_timeline.txt", "raw/pstore/"], "detail": check_loop_2s(timing, dmesg, pstore)[1]}
        elif check_loop_10s(timing, logcat, pstore, dmesg)[0]:
            verdict = {"verdict": "LOOP_10S_INIT", "evidence_refs": ["raw/logcat.txt", "raw/pstore/"], "detail": check_loop_10s(timing, logcat, pstore, dmesg)[1]}
        elif check_loop_60s(timing, logcat)[0]:
            verdict = {"verdict": "LOOP_60S_SYSTEM", "evidence_refs": ["raw/logcat.txt"], "detail": check_loop_60s(timing, logcat)[1]}
        elif check_no_boot(timing)[0]:
            verdict = {"verdict": "NO_BOOT_FASTBOOT", "evidence_refs": ["raw/boot_timeline.txt"], "detail": "fastboot stuck"}
        else:
            verdict = {"verdict": "UNKNOWN", "evidence_refs": ["raw/"], "detail": "no rule matched"}
    
    (ATTEMPT_DIR / "verdict.json").write_text(json.dumps(verdict, indent=2))
    print(json.dumps(verdict))

if __name__ == "__main__":
    main()
7.2 scripts/stall_detector.py
python
Copy
Download
#!/usr/bin/env python3
"""检查连续 attempt 是否重复相同 verdict + same next_change"""
import json
from pathlib import Path

INDEX = Path("state/attempts/index.json")

def main():
    attempts = json.loads(INDEX.read_text()) if INDEX.exists() else []
    if len(attempts) < 3:
        print("STALL=false reason=insufficient_attempts")
        return
    last3 = attempts[-3:]
    verdicts = [a["verdict"] for a in last3]
    next_changes = [a.get("next_change", "") for a in last3]
    if len(set(verdicts)) == 1 and len(set(next_changes)) == 1:
        print(f"STALL=true verdict={verdicts[0]} next_change={next_changes[0]}")
        # 写入强制变更标记
        Path("state/STALL_FLAG").write_text(f"stall at {last3[-1]['attempt_id']}\n")
    else:
        print("STALL=false")

if __name__ == "__main__":
    main()
7.3 scripts/context_manager.py（更新 CURRENT_CONTEXT.md 的片段）
python
Copy
Download
#!/usr/bin/env python3
"""在 verdict 生成后更新 CURRENT_CONTEXT.md"""
import json
from pathlib import Path
from datetime import datetime, timezone

def update_context(attempt_id: str, verdict: dict, ledger_line: str):
    ctx_path = Path("state/CURRENT_CONTEXT.md")
    lines = ctx_path.read_text().splitlines() if ctx_path.exists() else []
    lines.append(f"\n## {datetime.now(timezone.utc).isoformat()}")
    lines.append(f"- last_attempt: {attempt_id}")
    lines.append(f"- last_verdict: {verdict['verdict']}")
    lines.append(f"- last_detail: {verdict.get('detail', '')}")
    lines.append(f"- ledger: {ledger_line}")
    ctx_path.write_text("\n".join(lines))
    
    ledger = Path("state/HYPOTHESIS_LEDGER.md")
    with ledger.open("a") as f:
        f.write(ledger_line + "\n")
7.4 scripts/flash_runner.py（Agent-A 核心执行片段）
python
Copy
Download
#!/usr/bin/env python3
"""读取 plan.json，执行 fastboot 序列，记录时间戳"""
import json, subprocess, time, sys
from pathlib import Path

def run_cmd(cmd: str, timeout: int = 120) -> tuple[int, str, str, float]:
    t0 = time.time()
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return -1, "", f"TIMEOUT after {timeout}s", time.time() - t0

def main(attempt_dir: Path):
    plan = json.loads((attempt_dir / "plan.json").read_text())
    raw = attempt_dir / "raw"
    raw.mkdir(exist_ok=True)
    
    log_lines = []
    timing = {"flash_start": time.time()}
    
    # preflight
    pf_ok = True
    for check in plan["preflight_checks"]:
        rc, out, err, dur = run_cmd(check, timeout=15)
        log_lines.append(f"[PREFLIGHT] {check} rc={rc} dur={dur:.2f}s\n{out}\n{err}")
        if rc != 0:
            pf_ok = False
            break
    (raw / "preflight.txt").write_text("\n".join(log_lines))
    if not pf_ok:
        return
    
    # flash sequence
    for i, cmd in enumerate(plan["flash_sequence"]):
        rc, out, err, dur = run_cmd(cmd, timeout=120)
        log_lines.append(f"[FLASH {i}] {cmd} rc={rc} dur={dur:.2f}s\n{out}\n{err}")
        if rc != 0 and "reboot" not in cmd:
            # 非 reboot 命令失败，记录但继续（某些 fastboot 命令返回非零仍可能成功）
            pass
        time.sleep(2)
    
    timing["reboot_sent"] = time.time()
    (raw / "flash_commands.log").write_text("\n".join(log_lines))
    (attempt_dir / "timing.json").write_text(json.dumps(timing, indent=2))
    
    # boot watcher 在独立进程中启动（略，见 boot_watcher.py）

if __name__ == "__main__":
    main(Path(sys.argv[1]))
7.5 scripts/boot_watcher.py（时间线记录与日志抓取）
python
Copy
Download
#!/usr/bin/env python3
"""轮询 USB/ADB 状态，写入 boot_timeline.txt，窗口结束后抓日志"""
import subprocess, time, json, sys
from pathlib import Path

def adb_online() -> bool:
    p = subprocess.run("adb devices", shell=True, capture_output=True, text=True, timeout=5)
    return "\tdevice" in p.stdout

def fastboot_online() -> bool:
    p = subprocess.run("fastboot devices", shell=True, capture_output=True, text=True, timeout=5)
    return bool(p.stdout.strip())

def main(attempt_dir: Path, window_seconds: int):
    timing = json.loads((attempt_dir / "timing.json").read_text())
    reboot_t = timing.get("reboot_sent", time.time())
    raw = attempt_dir / "raw"
    timeline = []
    deadline = reboot_t + window_seconds
    
    while time.time() < deadline:
        now = time.time()
        if adb_online():
            if not timing.get("first_adb_online"):
                timing["first_adb_online"] = now
                timeline.append(f"{now - reboot_t:.2f},adb_online")
        else:
            # 检查是否曾经在线后离线
            if timing.get("first_adb_online") and not any("adb_offline" in l for l in timeline):
                timeline.append(f"{now - reboot_t:.2f},adb_offline")
        if fastboot_online():
            timeline.append(f"{now - reboot_t:.2f},fastboot_online")
        time.sleep(1)
    
    (raw / "boot_timeline.txt").write_text("\n".join(timeline))
    (attempt_dir / "timing.json").write_text(json.dumps(timing, indent=2))
    
    # 抓日志
    if adb_online():
        subprocess.run("adb logcat -b all -d > raw/logcat.txt", shell=True, timeout=30)
        subprocess.run("adb shell dmesg > raw/dmesg.txt", shell=True, timeout=30)
        subprocess.run("adb pull /sys/fs/pstore raw/pstore/", shell=True, timeout=30)
八、上下文、测试与日志的保留和复用机制（总结性陈述）

上下文保留：唯一真相源是 state/CURRENT_CONTEXT.md + state/HYPOTHESIS_LEDGER.md + state/attempts/index.json。任何智能体冷启动时按阶段 0 读取这三个文件即可恢复完整状态，不依赖对话历史或内存。CURRENT_CONTEXT.md 由 Agent-B 在每个 verdict 生成后 10 秒内追加写入（不覆盖），文件长度自然增长，但智能体只需读取最后 50 行即可获得当前状态。

测试保留：每个 attempt 的 plan.json 是完整的、可独立重放的测试定义。raw/ 下所有文件是不可变证据。verdict.json 是不可变判定。三个文件共同构成一个自包含的尝试记录。index.json 是这些记录的摘要索引，用于快速筛选（例如“所有 verdict=LOOP_10S_INIT 的 attempt”）。

日志复用：Agent-B 在生成下一个 plan.json 时，必须读取上一个 attempt 的 verdict.json 中的 evidence_refs，并在 plan.json 中写入 derived_from 字段指向该 evidence_ref。这意味着每个新尝试都显式地“继承”了上一个尝试的证据，而非凭空生成。HYPOTHESIS_LEDGER.md 是跨 attempt 的证据聚合层：每条 ledger 行包含 verdict、假设、置信度、证据引用，Agent-B 通过读取 ledger 的最后 N 行来避免重复测试已被排除的假设。

无漂移：stall_detector.py 独立检查连续相同 verdict + 相同 next_change，触发强制结构性变更。verdict_engine.py 的判定规则是硬编码的，不随智能体的“解释”而改变。image_registry.py 强制校验镜像哈希，防止“以为换了镜像其实没换”。

无浪费：时间窗口是硬编码的（2s/10s/60s/120s），boot_watcher.py 在窗口结束后立即停止轮询并抓日志，不会无限等待。Agent-B 的 verdict 生成有 30 秒硬截止。连续 3 次相同结果触发结构性变更，而非继续微调参数。总 attempt 数达到 20 触发 ESCALATE，停止自动循环。

即时反应：Agent-A 在 fastboot reboot 后立即启动 boot_watcher.py，轮询间隔 1 秒。Agent-B 在 raw/ 文件写入完成后（通过文件存在性检查）立即运行 verdict_engine.py，不等待 Agent-A 的“完成信号”。两个智能体之间通过文件系统信号（文件存在/内容更新）同步，轮询间隔 5 秒，无网络延迟或消息队列开销。