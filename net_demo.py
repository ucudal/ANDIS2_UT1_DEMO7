import time
import sys
import requests

URL = "http://127.0.0.1:8000"

def inefficient_client(total_requests=300, delay_between=0.05):
    print("Inefficient client (aggressive polling)...")
    start = time.time()
    ok = 0
    for i in range(total_requests):
        try:
            resp = requests.get(URL, timeout=2)
            if resp.status_code == 200:
                ok += 1
        except Exception as e:
            print(f"Error in request {i}: {e}")
        time.sleep(delay_between)
        if (i + 1) % 50 == 0:
            print(f"  Sent: {i+1}/{total_requests}")
    end = time.time()
    print(f"Completed OK: {ok}/{total_requests} en {end - start:.2f}s")

def efficient_client(total_requests=300, batch_size=30, delay_between_batches=2.0):
    print("Efficient client (batches)...")
    start = time.time()
    ok = 0
    sent = 0
    while sent < total_requests:
        remaining = total_requests - sent
        this_batch = min(batch_size, remaining)
        print(f"  Batch: sent {this_batch} requests...")
        for _ in range(this_batch):
            try:
                resp = requests.get(URL, timeout=2)
                if resp.status_code == 200:
                    ok += 1
            except Exception as e:
                print(f"Error in request: {e}")
            time.sleep(0.02)  # pequeño delay dentro del batch
        sent += this_batch
        print(f"  Acumulated: {sent}/{total_requests}")
        if sent < total_requests:
            print(f"  Pause of {delay_between_batches}s between batches...")
            time.sleep(delay_between_batches)
    end = time.time()
    print(f"Completadas OK: {ok}/{total_requests} en {end - start:.2f}s")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else "non-efficient"
    if mode == "efficient":
        efficient_client()
    else:
        inefficient_client()
