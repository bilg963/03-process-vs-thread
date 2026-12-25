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
    print(f"Process ID (PID): {os.getpid()} (tüm thread'ler aynı process içinde)")
    start_time = time.perf_counter()

    threads = []
    # Her görev için aynı process içinde yeni bir thread oluşturulur
    for task_id in range(1, NUM_TASKS + 1):
        thread = threading.Thread(target=cpu_bound_task, args=(task_id, WORK_SIZE))
        threads.append(thread)
        thread.start()

    # Tüm thread'lerin işini bitirmesini bekle
    for thread in threads:
        thread.join()

    elapsed = time.perf_counter() - start_time
    print(f"Multi thread: {elapsed:.1f}s")


if __name__ == "__main__":
    main()
