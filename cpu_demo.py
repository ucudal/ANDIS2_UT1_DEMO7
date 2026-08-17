import time
import math
import sys

def busy_work(duration_seconds=10):
    start = time.time()
    ops = 0
    while time.time() - start < duration_seconds:
        # Trabajo inútil de CPU
        x = math.sqrt(ops % 1000 + 1)
        ops += 1
    print(f"Busy work: {ops} operaciones en {duration_seconds}s")

def efficient_work(duration_seconds=10, chunk_time=0.1, sleep_time=0.1):
    start = time.time()
    ops = 0
    while time.time() - start < duration_seconds:
        # burst corto de CPU
        burst_start = time.time()
        while time.time() - burst_start < chunk_time:
            x = math.sqrt(ops % 1000 + 1)
            ops += 1
        # descanso explícito
        time.sleep(sleep_time)
    print(f"Efficient work: {ops} operaciones en {duration_seconds}s")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else "non-efficient"
    if mode == "efficient":
        efficient_work()
    else:
        busy_work()
