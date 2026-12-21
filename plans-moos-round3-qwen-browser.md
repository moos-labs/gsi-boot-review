# Round 3 — Qwen (browser)

- Registered free via Google button, assistant account moos.sherbo@gmail.com, no card.
- Model: Qwen4-Max, Thinking mode.
- Both repo links given directly: https://github.com/moos-labs/gsi-boot-review and https://github.com/moos-labs/gsi-race
- Read claim (honest partial, per browser report): gsi-race read in full; ~45 plan files in gsi-boot-review skimmed, not every file read in full.
- ⚠ ARCHIVE LIMIT: the only captured artifact is a 1-page browser PDF of the final viewport (browser-page-20261221T234633.033954011Z-1.pdf, 114349 B). It contains only the tail fragment of the answer (section 10.5, lines clipped at the right viewport edge), NOT the full answer text. The fragment below is extracted verbatim from that PDF (pdftotext); sidebar/UI text omitted. The full Qwen answer was not captured to a file and is not reconstructed here.
- Proposals are model output, unverified until tested on a lane.

---

## Verbatim fragment (PDF viewport tail, right-edge clipping preserved)

```text
10.5 Guest probe/sampler/re-arm (
scripts/guest-stage.sh , run on hvc1 root shell;
versioned — kills M-5)
exec "$@"
#!/system/bin/sh
# Raw-archiving guest stage. No head/cut on evide
OUT=/data/local/tmp/ev; mkdir -p "$OUT"
HS=/mnt/host; mkdir -p "$HS" 2>/dev/null
mount -t 9p -o trans=virtio,version=9p2000.L host
probe_write_ready() { echo ok > "$HS/.wprobe" 2>/
archive() { # name cmd... -> full output + comma
n=$1; shift
printf '%s\n' "$*" > "$OUT/$n.cmd"
"$@" > "$OUT/$n.txt" 2>&1
cp "$OUT/$n.txt" "$HS/$n.txt" 2>/dev/null || ec
}
# 1) binderfs census (cheapest check #1)
archive binder-census sh -c 'mount | grep -E "bin
# 2) 2s pid census with REAL dumps (fixes never-w
last=""
while [ ! -f /data/local/tmp/ev/stop-sampler ]; d
pids=$(pidof system_server || true); up=$(cut -
echo "$up $pids" >> "$HS/ss-samples.txt"
if [ "$pids" != "$last" ]; then
echo "HARNESS-SS-TRANSITION uptime=$up before
if probe_write_ready; then
logcat -d -b all > "$HS/ss-dump-$up-logcat
dmesg > "$HS/ss-dump-$up-dmesg.txt" 2>&1
logcat -d -b kernel > "$HS/ss-dump-$up-init
for f in logcat dmesg init; do
[ -s "$HS/ss-dump-$up-$f.txt" ] || echo "
```
