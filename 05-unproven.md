# Unproven — proposals with falsifiers

## Three cheapest next checks, in order (I)
1. Next-lane item (no lanes running): `mount | grep -E 'binder|ashmem'` + kernel `CONFIG_ANDROID_BINDERFS` from live shell. Settles binderfs thesis (falsified as frame-rejection cause by artifact; alive only for system_server restarts).
2. vndk counterfactual: one lane odsign setting removed, one restored, same checks.
3. One input event → one changed pixel. Only proof of realtime.

## Proposals
- Pid-keyed started/service_lost reset (I): highest-value untested guest-side change. Falsifier: intent re-fires into new framework or not.
- Cohere surface-binding before screencap (I): design change independent of activity string.
- Model hypotheses (M): cortex-a76/a57 A/B, SVE on/off, GICv3, tb-size, virtio-blk cache=unsafe/io_uring, ramfb vs virtio-gpu, skiagl/30Hz, dexopt off, delayed host-adb. None tested; variant matrix in evidence-model-fanout-mine-decisive-experiment-matrix-20261221.md. Disproven live (M): `screencap -d 0` invalid Display Id.
- Mistral DeepLinkHomepageActivity exclusion (I): hypothesis from code comment, correct code basis (main:308 excludes homepage.*), run claim unsourced.
