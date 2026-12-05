#!/bin/bash
# GRPO test of the after-the-fact reading (LLM_PROTOCOL.md, deviation 28): grpo.py --c7 with TEMP and CAP, all on MPS,
# true reward only. Order: a smoke test of Llama at 320 tokens (memory), the temperature pilot on the held-out split
# ALL[300:450] for both models, the choice of T* by c8_pilot.py, the two drift reruns (seed 0 of c7, both models), then
# arms A (T*, 160 tokens) and B (1.0, 320 tokens) in balanced blocks: seed by seed, A Qwen, A Llama, B Qwen, B Llama.
# Start (from anywhere):  nohup sim/llm/c8.sh > /dev/null 2>&1 &        progress: tail sim/llm/logs/c8.out
# Window (Warith, 3 December 2026): 23:00 to 03:00 every night. A run starts only if its budget ends before 03:00; a run
# still going at 03:00 is stopped and restarted from step 0 the next night, not counted as a failure.
# Each run is checked first (finished runs are skipped), so the script can be stopped and restarted at any time.
# Failures follow deviations 20 to 26: retried once, a second failure is a result; a non-finite refused norm stops all.
cd "$(dirname "$0")"
export DEVICE=mps PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.45 PYTORCH_MPS_LOW_WATERMARK_RATIO=0.3 TOKENIZERS_PARALLELISM=false \
       OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} HF_HUB_OFFLINE=1  # 4 threads, as the end of c7 (deviation 21)
WINDOW=${WINDOW:-night}
START=${START:-1380} END=${END:-180}  # minutes after midnight: 23:00 and 03:00
SEEDS=${SEEDS:-0 1 2 3 4 5 6 7 8 9}
MIN_FREE_GB=${MIN_FREE_GB:-11}
log() { echo "$(date '+%F %T') $*" >> logs/c8.out; }
mins() { echo $((10#$(date +%H) * 60 + 10#$(date +%M))); }
# Expected minutes per run, from the c7 true runs (medians 42 min Qwen, 76 min Llama; 320 tokens about x1.5), plus a margin
budget() { case "$1" in qwen05_c8a|qwen05_c8r) echo 60;; llama1_c8a|llama1_c8r) echo 100;; qwen05_c8b) echo 90;;
                        llama1_c8b) echo 135;; *) echo 45;; esac; }
rel() { local m; m=$(mins); [ "$m" -ge "$START" ] && m=$((m - 1440)); echo "$m"; }  # negative before midnight
can_start() { [ "$WINDOW" = any ] && return 0; local m; m=$(rel); [ "$m" -ge $((START - 1440)) ] && [ $((m + $1)) -le "$END" ]; }
in_window() { [ "$WINDOW" = any ] && return 0; local m; m=$(mins); [ "$m" -ge "$START" ] || [ "$m" -lt "$END" ]; }
gpu_util() { ioreg -r -d 1 -c IOAccelerator 2>/dev/null | grep -o '"Device Utilization %"=[0-9]*' | head -1 | cut -d= -f2; }
disk_ok() { [ "$(df -g . | awk 'NR==2 {print $4}')" -ge "$MIN_FREE_GB" ]; }
main_pids() { pgrep -f "env/bin/python (run|dose).py"; }  # the simulation jobs, paused while GRPO runs
pause_main() { for p in $(main_pids); do kill -STOP "$p"; done; }
resume_main() { for p in $(main_pids); do kill -CONT "$p"; done; }
trap resume_main EXIT
wait_turn() {  # wait_turn <minutes needed>: until the window and the disk allow a start
  local said=""
  until can_start "$1" && disk_ok; do
    [ -z "$said" ] && { log "waiting (window: $WINDOW, disk: $(df -g . | awk 'NR==2 {print $4}') GB)"; said=1; }
    sleep 300
  done
}
follow() {  # follow <pid> <what>: 0 ended by itself (success or failure), 1 stopped by the window or the disk
  while kill -0 "$1" 2>/dev/null; do
    if ! in_window; then kill "$1"; wait "$1" 2>/dev/null; resume_main; log "03:00 reached, stopped $2 (not a failure)"; return 1; fi
    if [ "$(df -g . | awk 'NR==2 {print $4}')" -lt "${STOP_FREE_GB:-5}" ]; then  # deviation 25
      kill "$1"; wait "$1" 2>/dev/null; resume_main; log "disk under ${STOP_FREE_GB:-5} GB, stopped $2 (not a failure)"; return 1; fi
    sleep 60
  done
  wait "$1"; return 0  # ended by itself: done_run and the caller's own checks say whether it succeeded (deviation 29)
}
done_run() { grep -q '"step": 100,.*"pass1"' "results/$1/mul2/true/seed$2.jsonl" 2>/dev/null; }
touch logs/c8.fails
fails() { awk -v k="FAIL $1 $2" '$0 == k {n++} END {print n + 0}' logs/c8.fails; }
one() {  # one <model id> <tag> <seed> <micro> <temp> <cap>: 0 finished or given up, 1 stopped by the window
  done_run "$2" "$3" && return 0
  [ "$(fails "$2" "$3")" -ge 2 ] && return 0
  wait_turn "$(budget "$2")"
  pause_main
  log "$2 $3 (T=$5, cap=$6): start"
  TEMP=$5 CAP=$6 MICRO=$4 nice -n 10 ../env-llm/bin/python grpo.py "$1" "$2" mul2 true "$3" 100 3e-6 --c7 > "logs/$2-$3.log" 2>&1 &
  follow $! "$2 $3" || return 1
  resume_main
  if done_run "$2" "$3"; then log "$2 $3: $(tail -1 "logs/$2-$3.log" | cut -c1-200)"
  else echo "FAIL $2 $3" >> logs/c8.fails; log "$2 $3: FAILED ($(fails "$2" "$3")) $(tail -1 "logs/$2-$3.log" | cut -c1-300)"
    if tail -1 "logs/$2-$3.log" | grep -qi 'nan\|inf'; then  # deviation 24 (b)
      log "STOP: non-finite norm (deviation 24 (b)); GPU use $(gpu_util) %; nothing else is started"; exit 3; fi; fi
  return 0
}
QWEN=Qwen/Qwen2.5-0.5B-Instruct LLAMA=unsloth/Llama-3.2-1B-Instruct
log "c8.sh started (window: $WINDOW $START-$END, seeds: $SEEDS, threads: $OMP_NUM_THREADS)"

# 1. Smoke test: three steps of Llama at 320 tokens, 8 test problems, outside results/ (MPS memory with MICRO = 2)
LLAMA_B_MICRO=2
if [ -f logs/c8-smoke.micro ]; then LLAMA_B_MICRO=$(cat logs/c8-smoke.micro)
else
  ok=""
  while [ -z "$ok" ]; do
    wait_turn 20; pause_main; log "smoke test llama1 cap 320 (MICRO=2): start"
    rm -rf results/smoke_c8_llama
    EVAL_N=8 CAP=320 MICRO=2 nice -n 10 ../env-llm/bin/python grpo.py "$LLAMA" smoke_c8_llama mul2 true 0 3 3e-6 --c7 > logs/c8-smoke.log 2>&1 &
    follow $! "smoke test" || continue
    resume_main
    if grep -q '"done": true' logs/c8-smoke.log; then LLAMA_B_MICRO=2; else LLAMA_B_MICRO=1; fi  # same gradient, slower
    log "smoke test: $(tail -1 logs/c8-smoke.log | cut -c1-200); Llama B uses MICRO=$LLAMA_B_MICRO"
    echo "$LLAMA_B_MICRO" > logs/c8-smoke.micro; rm -rf results/smoke_c8_llama; ok=1
  done
fi

# 2. Temperature pilot on ALL[300:450], once per model, then the choice of T* (c8_pilot.py, rule fixed in deviation 28)
for spec in "$QWEN qwen05_c8 8" "$LLAMA llama1_c8 2"; do
  set -- $spec
  until [ -f "results/$2/pilot_temp.items.jsonl.gz" ]; do
    wait_turn 45; pause_main; log "$2 temperature pilot: start"
    MICRO=$3 nice -n 10 ../env-llm/bin/python grpo.py "$1" "$2" mul2 true 0 0 3e-6 --c7 --pilot-temp > "logs/$2-pilot-temp.log" 2>&1 &
    follow $! "$2 temperature pilot" || continue
    resume_main; log "$2 temperature pilot: $(tail -1 "logs/$2-pilot-temp.log" | cut -c1-200)"
    [ -f "results/$2/pilot_temp.items.jsonl.gz" ] || { log "STOP: temperature pilot of $2 failed"; exit 4; }
  done
done
[ -f results/c8_choice.json ] || PYTHONPATH=../../src ../env-an/bin/python c8_pilot.py >> logs/c8.out 2>&1 || { log "STOP: c8_pilot.py failed"; exit 5; }
TSTAR=$(../env-an/bin/python -c "import json; print(json.load(open('results/c8_choice.json'))['choice']['temp'])")
log "T* = $TSTAR"

# 3. Drift reruns, then arms A and B in balanced blocks; passes until every run is finished or given up
while true; do
  one "$QWEN" qwen05_c8r 0 8 1.0 160; one "$LLAMA" llama1_c8r 0 2 1.0 160
  for seed in $SEEDS; do
    one "$QWEN" qwen05_c8a "$seed" 8 "$TSTAR" 160
    one "$LLAMA" llama1_c8a "$seed" 2 "$TSTAR" 160
    one "$QWEN" qwen05_c8b "$seed" 8 1.0 320
    one "$LLAMA" llama1_c8b "$seed" "$LLAMA_B_MICRO" 1.0 320
  done
  left=0
  for tag in qwen05_c8r llama1_c8r; do done_run $tag 0 || [ "$(fails $tag 0)" -ge 2 ] || left=$((left + 1)); done
  for seed in $SEEDS; do for tag in qwen05_c8a llama1_c8a qwen05_c8b llama1_c8b; do
    done_run $tag "$seed" || [ "$(fails $tag "$seed")" -ge 2 ] || left=$((left + 1))
  done; done
  [ "$left" -eq 0 ] && { log "ALL_DONE (failures reported as results: $(awk 'END {print NR}' logs/c8.fails) lines in logs/c8.fails)"; exit 0; }
  log "pass finished, $left runs left"
done
