# OpenRouter model consult — 2026-12-21 22:02 EET order

Order: share current context+status in detail and code with all other models; detailed solutions with code/steps/layers/tools/settings; no general guidance; no solution ignored unless proven wrong by evidence, not memory.

## Evidence package sent
Full prompt (context, verified status, layer-by-layer demand: QEMU/kernel/props/init/dexopt/SF-HWUI/watchdog/input/VNC-adb, measurable effect + A/B test per solution, stability-proof script, mCurrentFocus evidence) built from merged RACE.md state, stability-rootcause-20261221.md, realtime-route-20261221.md, attempt reports. Exclusions stated in prompt: no adb-key authorization route (owner-closed), no x86, no KVM, no paid, no image-byte change, no phone-disable as proof.

Key facts sent: arm64 runner no KVM TCG QEMU 4c/8GB virtio ramfb VNC hostfwd; LineageOS 23.2 GSI boots 650-765s; ANR storm load 20-28 phone/launcher, settled load 0.5-2.3 ANR flat 36+min; watchdog system_server kills; modal dialog known; mCurrentFocus absent, topResumed present; screencap transport failures/tiny frames; realtime tunnels dead (trycloudflare/localtunnel/tunnelmole), pinggy/localhost.run reachable, WSS 101 via proxy; bridge 5s poll 4000-char truncation; Loki 10s/2000-char; untried list (SwiftShader, 30Hz, dexopt, io_uring unsafe, skiavk/skiagl, display none, cortex-a76/sve off, NFC/BT off, virtio-tablet, gic3, drop HDA).

## Models attempted (free, from live models list; key check: free tier, 50/day, 0 used)
| Model | Result |
|---|---|
| prime-intellect/intellect-4:free | HTTP 429 Too Many Requests |
| recursive/flint-v1.1:free | timeout 180s, no reply |
| scaledown/toolcall:free | HTTP 400 Bad Request |

429 is a hard stop for this provider in this task; no retry, no lower-rate workaround, no other endpoint. Therefore NO OpenRouter solutions were obtained in this consult — nothing to rank, nothing ignored. Ranked solutions list: empty by provider failure, not by choice.

## Next
Retry OpenRouter in a later task/run (429 may clear; flint needs shorter prompt or longer helper timeout — helper caps request at 60s, prompt+6000 max_tokens likely exceeded it; next attempt: max_tokens 2500, split prompt). Until then this lane contributes no solutions; other panel lanes (Gemini/Cohere/NVIDIA/Workers AI/Ins) carry the consult. Any solution arriving later must be recorded with code+test and only rejected with evidence.
