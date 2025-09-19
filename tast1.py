import asyncio
import random
import time

async def random_work(i: int):
    delay = random.randint(1, 3)
    await asyncio.sleep(delay)
    print(f"Задача {i} завершилася за {delay} сек.")

async def sequential_run():
    start = time.time()
    for i in range(1, 6):
        await random_work(i)
    duration = time.time() - start
    print(f"Час послідовного виконання: {duration} сек.")
    return duration

async def concurrent_run():
    start = time.time()
    tasks = [random_work(i) for i in range(1, 6)]
    await asyncio.gather(*tasks)
    duration = time.time() - start
    print(f"Час конкурентного виконання: {duration} сек.")
    return duration

async def main():
    seq_time = await sequential_run()
    con_time = await concurrent_run()

    print("\nПорівняння:")
    print(f"Послідовно: {seq_time:.2f} сек.")
    print(f"Конкурентно: {con_time:.2f} сек.")

if __name__ == "__main__":
    asyncio.run(main())
