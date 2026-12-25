import os
import threading
import time

NUM_TASKS = 4
WORK_SIZE = 25_000_000


def cpu_bound_task(task_id: int, n: int) -> int:
    """İşlemciyi yoğun kullanan (CPU-bound) örnek hesaplama görevi."""
    total = 0
    for i in range(n):
        total += i * i
    return total


def main() -> None:
    print(f"Process ID (PID): {os.getpid()} | Thread ID: {threading.get_ident()}")
    start_time = time.perf_counter()

    # Tüm görevler tek bir thread üzerinde sırayla (ardışık) çalıştırılır
    for task_id in range(1, NUM_TASKS + 1):
        cpu_bound_task(task_id, WORK_SIZE)

    elapsed = time.perf_counter() - start_time
    print(f"Single thread: {elapsed:.1f}s")


if __name__ == "__main__":
    main()
