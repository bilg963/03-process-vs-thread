import multiprocessing
import os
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
    print(f"Ana Process ID (PID): {os.getpid()}")
    start_time = time.perf_counter()

    processes = []
    # Her görev için ayrı bellek alanına sahip yeni bir process oluşturulur
    for task_id in range(1, NUM_TASKS + 1):
        process = multiprocessing.Process(
            target=cpu_bound_task, args=(task_id, WORK_SIZE)
        )
        processes.append(process)
        process.start()

    # Oluşturulan alt process'lerin PID'lerini göster
    child_pids = [p.pid for p in processes]
    print(f"Alt Process ID'leri (PID): {child_pids}")

    # Tüm process'lerin işini bitirmesini bekle
    for process in processes:
        process.join()

    elapsed = time.perf_counter() - start_time
    print(f"Multi process: {elapsed:.1f}s")


if __name__ == "__main__":
    main()
