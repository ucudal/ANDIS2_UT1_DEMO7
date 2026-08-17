import time
import sys
import os

FILE_NAME = "demo_output.dat"

def write_inefficient(size_mb=50):
    print("Escritura ineficiente...")
    blocks = size_mb * 1024  # bloques de 1 KB
    step = max(1, blocks // 100)
    with open(FILE_NAME, "wb") as f:
        for i in range(blocks):
            f.write(os.urandom(1024))
            f.flush()
            if i % 256 == 0:
                os.fsync(f.fileno())
            time.sleep(0.002)
            if i % step == 0 and i > 0:
                print(f"  Progreso ineficiente: {i/blocks*100:.1f}%")

def write_efficient(size_mb=50):
    print("Escritura eficiente...")
    blocks = size_mb * 1024 # bloques de 1 KB
    with open(FILE_NAME, "wb") as f:
        buffer = bytearray()
        for i in range(blocks):
            buffer.extend(os.urandom(1024))
            if len(buffer) >= 1024 * 1024:  # 1 MB
                f.write(buffer)
                buffer.clear()
                time.sleep(0.002)
                if i % 10240 == 0 and i > 0:
                    print(f"  Progreso eficiente: {i/blocks*100:.1f}%")
        if buffer:
            f.write(buffer)
        f.flush()
        os.fsync(f.fileno())

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) == 2 else "non-efficient"
    t0 = time.time()
    if mode == "efficient":
        write_efficient()

    else:
        write_inefficient()
    t1 = time.time()
    print(f"Tiempo total: {t1 - t0:.2f}s")
