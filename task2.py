import asyncio
import random

async def random_work(i: int):
    delay = random.randint(1, 3)
    await asyncio.sleep(delay)
    print(f"Задача {i} завершилася за {delay} сек.")

async def main():
    tasks = [random_work(i) for i in range(1, 6)]

    try:
        result = await asyncio.wait_for(asyncio.gather(*tasks), timeout=2.0)
        print("Усі задачі", result)
    except asyncio.TimeoutError:
        print("Ті що перевищели 2с, задачу не виконано!")

if __name__ == '__main__':
    asyncio.run(main())