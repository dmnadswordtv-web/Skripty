#!/usr/bin/env python3
"""
casovac.py – Timer for ChattingApp.

Outputs IPC tokens on stdout that the host app's _drain() intercepts:
  READY        – timer is initialised and running
  RESTART_NOW  – host should click the restart sequence
  PRESS_V      – host should press 'v' to resume chatting

CLI args (all durations in seconds):
  --delegate                   always set by the host
  --interval-min / --interval-max   random wait between breaks
  --pause-min    / --pause-max      random break duration
  --work                            optional total work-time cap
"""
import argparse
import random
import sys
import time


def _ts():
    return time.strftime("%H:%M:%S")


def main():
    ap = argparse.ArgumentParser(description="ChattingApp timer")
    ap.add_argument("--delegate", action="store_true")
    ap.add_argument("--interval-min", type=int, required=True,
                    help="Min seconds between breaks")
    ap.add_argument("--interval-max", type=int, required=True,
                    help="Max seconds between breaks")
    ap.add_argument("--pause-min", type=int, required=True,
                    help="Min break duration (seconds)")
    ap.add_argument("--pause-max", type=int, required=True,
                    help="Max break duration (seconds)")
    ap.add_argument("--work", type=int, default=0,
                    help="Total work-time cap in seconds (0 = unlimited)")
    args = ap.parse_args()

    if args.interval_min > args.interval_max:
        args.interval_min, args.interval_max = args.interval_max, args.interval_min
    if args.pause_min > args.pause_max:
        args.pause_min, args.pause_max = args.pause_max, args.pause_min

    print(f"[casovac] interval {args.interval_min}-{args.interval_max}s, "
          f"pause {args.pause_min}-{args.pause_max}s"
          + (f", work cap {args.work}s" if args.work else ""),
          flush=True)

    print("READY", flush=True)

    start = time.monotonic()
    cycle = 0

    while True:
        wait = random.randint(args.interval_min, args.interval_max)
        print(f"[{_ts()}] Next break in {wait}s …", flush=True)

        elapsed = 0
        while elapsed < wait:
            chunk = min(1, wait - elapsed)
            time.sleep(chunk)
            elapsed += chunk
            if args.work > 0 and (time.monotonic() - start) >= args.work:
                print(f"[{_ts()}] Work-time limit reached – stopping.", flush=True)
                return

        cycle += 1
        pause = random.randint(args.pause_min, args.pause_max)
        print(f"[{_ts()}] Break #{cycle} – pause {pause}s", flush=True)

        print("RESTART_NOW", flush=True)

        slept = 0
        while slept < pause:
            chunk = min(1, pause - slept)
            time.sleep(chunk)
            slept += chunk
            if args.work > 0 and (time.monotonic() - start) >= args.work:
                print(f"[{_ts()}] Work-time limit reached during break – stopping.", flush=True)
                return

        print(f"[{_ts()}] Resuming …", flush=True)
        print("PRESS_V", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[casovac] Interrupted.", flush=True)
        sys.exit(0)
