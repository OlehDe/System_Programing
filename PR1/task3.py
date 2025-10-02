import asyncio
import random


async def worker(i: int, sem: asyncio.Semaphore):
    async with sem:
        print(f"Задача {i} почала виконання")
        delay = random.uniform(0.1, 1.0)
        await asyncio.sleep(delay)
        print(f"Задача {i} завершилася за {delay} сек.")

async def main():
    semaphore = asyncio.Semaphore(1)
    tasks = [worker(i, semaphore) for i in range(1, 51)]
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())
