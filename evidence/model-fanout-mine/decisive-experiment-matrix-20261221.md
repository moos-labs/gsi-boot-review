# Decisive experiment matrix — 2026-12-21 22:02 EET order
Auditor lane. Sources read: merged RACE.md main 8320747a (294182 B, tail incl. 21:45 quarter + Not-yet-proven), stability-rootcause, realtime-route, settings-audit-moos, attempt reports, v53-arm64 boot-test.yml e01c373c 89768 B (harness pinned 71586dc1, QEMU_MEM=8192, anim0+bootanim kill+pm disable phone baked lines 900-911, websockify/noVNC 1013-1021, localtunnel dead).
No Slack, no LIVE-CMD. AlphaCode not used: design task, no code draft needed beyond diffs below.

## Why attempts repeat without terminal progress (auditor verdict)
1. **Pool of clones, not experiments.** 5 lanes run identical config (same workflow, MEM8192 SMP4 ramfb, same baked settings). Each lane re-measures the same first-boot ANR storm; outcome variance is timing noise, not information. No lane differs by one named variable, so no result can attribute cause.
2. **Quarter loop optimizes the grader, not the guest.** Every quarter since ~18:30 landed check.py fixes; suite line stayed pass=8 skip=5 all evening. The 5 SKIPs (win-evidence, frame-pixel, frame-dialog, stream-milestones, focus-dialog) are missing *evidence production*, and no quarter produced the evidence — it hardened the checker instead. Compliance % rose 60→72 while stability/realtime stayed unproven: metric moved, terminal state did not.
3. **Probes were broken, verdicts consumed quarters.** Focus probe truncated by grep+head (rootcause §2); frame judged by size/sha, content never transferred (4000-char bridge truncation); mCurrentFocus absent in seq198-202 because probe/host state, still UNPROVEN. Quarters debated absence created by the probe.
4. **Window expiry resets the only good state.** Settled lanes (load ~1.3, ANR flat 36-45 min) expire at 55-60 min and are replaced by young storm lanes. Stability evidence is thrown away on schedule; the pool is permanently young on average.
5. **Known blockers named, not landed.** UsbDebuggingActivity modal (host adb connect to fresh userdata), localtunnel dead 8/8, frame relay not built, milestones not emitted. Each was diagnosed in writing; none got a workflow diff. Diagnosis without diff = repeat.
6. **Settings audit never executed.** settings-audit-moos ranked 19 changes with A/B order on 2026-12-21; RACE.md Not-yet-proven still lists SwiftShader direct, 30Hz, dexopt, cache unsafe+io_uring, gic3, virtio-tablet, hw_timeout, phone-disable necessity. Zero were run as lanes.

## Layers never actually changed/measured
| Layer | Current (proven) | Never tried |
|---|---|---|
| Display | virtio-gpu-pci + ramfb, VNC always | ramfb off; -display none boot lanes |
| Graphics | ANGLE→Vulkan→SwiftShader, SF 243-265% | ro.hardware.egl=swiftshader; debug.hwui.renderer skiagl vs skiavk |
| Refresh | 60Hz assumed, anim0 | peak_refresh_rate=30 |
| CPU | -smp 4 on 4 host cores, -cpu max SVE | smp3; cortex-a76 / sve=off,pmu=off |
| Disk | writeback default | cache=unsafe,aio=io_uring,num-queues=4 |
| ART | dexopt verify first boot | disable_bg_dexopt; pm compile -m speed hot pkgs |
| Input | qemu-xhci usb-tablet/kbd | virtio-tablet/keyboard-pci |
| Audio | intel-hda | remove + -audio none |
| RAM | 8192 | 6144/4096 A/B |
| Host adb | connect at start → RSA modal | no host connect until settle marker |
| Frame path | screencap size/sha only | Loki frame relay; chunked full frame + content judge |
| Tunnel | localtunnel (dead) | pinggy/localhost.run + auth; CF named tunnel |

## ONE decisive matrix — stop clone pool, run waves
Rule: every lane = control + exactly ONE variable. Same image/sha gate, same probe seq, same metrics. Two waves of 5 (pool size), then winner-combine wave. No quarter PR until a wave completes; suite run once per wave on real evidence.

### Enabling diff (once, before wave 1)
Add workflow_dispatch input `variant` (string, default control) to boot-test.yml; pass as env EXP_VARIANT into run-pass.sh invocation (line 1173) and into harness patch step; each variant = one sed/env branch, printed as `EXP variant=<name>` first serial line so suite/log binding is unambiguous. Bridge truncation 4000→60000 and ETag 1s poll in same diff (realtime-route Rank 2) so frame evidence can actually arrive.

### Wave 1 — host/QEMU layer (biggest suspected CPU thieves)
| Lane | Variant | Exact change | Hypothesis |
|---|---|---|---|
| A | control | none | baseline storm numbers |
| B | noramfb | remove ramfb device from QEMU cmdline in harness vm script (keep virtio-gpu-pci) | ramfb full-frame redraw steals TCG CPU |
| C | nodisplay | `-display none`, no websockify/VNC step | VNC encode competes during boot |
| D | smp3 | QEMU SMP 4→3 | host main/VNC/IO thread starved |
| E | cpu76 | `-cpu cortex-a76` (fallback max,sve=off,pmu=off if boot fails) | SVE emulation cost |

### Wave 2 — guest layer (run regardless; combine later)
| Lane | Variant | Exact change | Hypothesis |
|---|---|---|---|
| F | hz30 | `settings put system peak_refresh_rate 30` + min_refresh_rate 30 in WIN-SETTINGS block | SF wakeups halved |
| G | skiagl | `setprop debug.hwui.renderer skiagl` before SF restart point in win-live | one less translation layer |
| H | diskunsafe | drive `cache=unsafe,aio=io_uring,num-queues=4` | first-boot write storm |
| I | nodexopt | `cmd package compile --reset` skip; `settings put global disable_bg_dexopt 1` equivalent prop at first boot | dexopt storm removed |
| J | nohostadb | host logcat-pull/frame adb connect delayed until WIN min>=10 settle marker | no RSA modal; dialog was host-induced |

Explicitly excluded: adb key authorization/seeding (refused step, not recreated). Lane J tests dialog absence by not provoking it.

### Metrics every lane (identical probe, chat seq)
- t_boot: flash-done → image boot_completed (s)
- anr_0_10, anr_10_30: am_anr count in windows after boot_completed
- t_settle: first time load1 <2.0 sustained 3 probes
- frame_ok: screencap success + bytes + sha; content judged once per lane via chunked transfer
- focus: mCurrentFocus/topResumed at settle (launcher expected, no modal)
- settings_ms: `am start -W -a android.settings.SETTINGS` TotalTime on settled lane
- pid_stable: phone pid unchanged 30 min; no new /data/anr file in settle window
- suite line with produced evidence (frame PNG present for win-evidence)

### Pass/fail
- Variant wins if vs control same wave: anr_0_10 reduced ≥50% OR t_settle reduced ≥30%, with t_boot not worse >10% and frame_ok+focus present.
- Stability PROVEN (Muhammad definition) only on a lane with: 30 min settle, zero new ANR, focus=launcher→Settings→launcher, frame content judged no dialog, settings_ms printed, pid_stable. Anything less = unproven, stated plainly.
- Variant that breaks boot (no boot_completed by 900s doom rule) = FAIL recorded, lane replaced by next variant, never retried unchanged.

### Wave 3 — combine winners, then realtime
Combine wave1+2 winners in one lane + control repeat. If stability proven: realtime in order (realtime-route ranks): (1) input tap/swipe before-after sha+focus proof via bridge; (2) Loki frame relay 640px JPEG q60 base64 lines, frame/10-15s; (3) pinggy ssh -R replacing localtunnel WITH VNC password/basic-auth (public repo issue = world-readable URL, gate mandatory), localhost.run fallback; (4) CF named tunnel durable. Drawing last, swipe segments + frame-after.
Realtime pass: command chosen after boot visibly changes frame within measured latency, picture judged by Muhammad-grade content, repeated 3x.

## Process fix (so this does not repeat)
- No identical-config replacement lanes: every dispatch carries variant name or is control-repeat by design.
- Quarter lands evidence or a variant result, not only checker fixes; SKIP older than 2 quarters becomes the quarter's landed fix.
- Settled lane near window end: harvest full frame+focus+suite BEFORE expiry; expiry without harvest = defect.
- Compliance % reported only beside terminal states (stability proven y/n, realtime proven y/n, variants decided n/10).
