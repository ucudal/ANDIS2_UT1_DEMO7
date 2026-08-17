import time
import psutil
import sys
import subprocess

def print_header():
    print(f"{'Sec':>6}  {'CPU%':>6}  {'RAM%':>6}  "
          f"{'Disk R/s':>10}  {'Disk W/s':>10}  "
          f"{'Net Sent KB/s':>15}  {'Net Rec KB/s':>15}")

def write_status(line):
    sys.stdout.write("\033[2K\r" + line)
    sys.stdout.flush()

def read_system_metrics(previous_disk, previous_net, interval):
    disk = psutil.disk_io_counters()
    net = psutil.net_io_counters()
    return (
        (disk.read_bytes - previous_disk.read_bytes) / interval / 1024,
        (disk.write_bytes - previous_disk.write_bytes) / interval / 1024,
        (net.bytes_sent - previous_net.bytes_sent) / interval / 1024,
        (net.bytes_recv - previous_net.bytes_recv) / interval / 1024,
        disk,
        net,
    )

def monitor(duration_seconds=None, interval=1.0):
    print_header()
    # Línea inicial de métricas (vacía)
    print()
    prev_disk = psutil.disk_io_counters()
    prev_net = psutil.net_io_counters()
    start_time = time.time()

    try:
        while True:
            now = time.time()
            elapsed = now - start_time

            if duration_seconds is not None and elapsed > duration_seconds:
                break

            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent

            (disk_read_per_s, disk_write_per_s, net_sent_per_s,
             net_recv_per_s, prev_disk, prev_net) = read_system_metrics(
                 prev_disk, prev_net, interval
             )

            line = (
                f"{int(elapsed):6d}  "
                f"{cpu:6.1f}  "
                f"{ram:6.1f}  "
                f"{disk_read_per_s:10.1f}  "
                f"{disk_write_per_s:10.1f}  "
                f"{net_sent_per_s:15.1f}  "
                f"{net_recv_per_s:15.1f}"
            )

            write_status(line)
            time.sleep(interval)
    except KeyboardInterrupt:
        pass

    print()  # salto de línea final


def monitor_process(pid, duration_seconds=None, interval=1.0, process_handle=None):
    process = psutil.Process(pid)
    print(f"Monitoring process {pid}: {process.name()}")
    print_header()
    process.cpu_percent(interval=None)
    prev_disk = psutil.disk_io_counters()
    prev_net = psutil.net_io_counters()
    start_time = time.time()

    try:
        while True:
            time.sleep(interval)
            elapsed = time.time() - start_time

            if process_handle is not None and process_handle.poll() is not None:
                break

            if duration_seconds is not None and elapsed > duration_seconds:
                break

            try:
                process_cpu = process.cpu_percent(interval=None)
                ram = process.memory_percent()
                (disk_read_per_s, disk_write_per_s, net_sent_per_s,
                 net_recv_per_s, prev_disk, prev_net) = read_system_metrics(
                     prev_disk, prev_net, interval
                 )
            except psutil.NoSuchProcess:
                break

            write_status(
                f"{int(elapsed):6d}  {process_cpu:6.1f}  "
                f"{ram:6.1f}  {disk_read_per_s:10.1f}  "
                f"{disk_write_per_s:10.1f}  {net_sent_per_s:15.1f}  "
                f"{net_recv_per_s:15.1f}",
            )
    except KeyboardInterrupt:
        pass

    print()

if __name__ == "__main__":
    # Uso:
    #   python monitor_resources.py             -> monitoriza todo el sistema
    #   python monitor_resources.py PID         -> monitoriza un proceso concreto
    #   python monitor_resources.py -- python3 cpu_demo.py efficient
    #       -> lanza y monitoriza el comando automáticamente
    pid = None
    command = None
    if "--" in sys.argv:
        separator = sys.argv.index("--")
        if separator != 1:
            print("Usage: python monitor_resources.py -- command [arguments]")
            sys.exit(1)
        command = sys.argv[separator + 1:]
        if not command:
            print("Missing command after --")
            sys.exit(1)
    elif len(sys.argv) == 2:
        try:
            pid = int(sys.argv[1])
        except ValueError:
            print("PID should be an integer.")
            sys.exit(1)

    if command is not None:
        target = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        try:
            monitor_process(
                target.pid,
                interval=1.0,
                process_handle=target,
            )
        finally:
            if target.poll() is None:
                target.terminate()
            output, _ = target.communicate()
            if output:
                print("\nProcess output:")
                print(output, end="")
    elif pid is None:
        monitor(interval=1.0)
    else:
        monitor_process(pid, interval=1.0)
