import asyncio
import aiohttp
import os
import time

BASE_URL = "https://picsum.photos/200/300"
SAVE_DIR = "images"

async def download_image(session: aiohttp.ClientSession, i: int):
    url = BASE_URL
    async with session.get(url) as response:
        if response.status == 200:
            content = await response.read()
            filename = f"{SAVE_DIR}/img_{int(time.time() * 1000)}_{i}.jpg"
            with open(filename, "wb") as f:
                f.write(content)
            print(f"Зображення {i} збережено як {filename}")
        else:
            print(f"Помилка завантаження {i}: статус {response.status}")

async def sequential_download(n: int):
    start = time.time()
    async with aiohttp.ClientSession() as session:
        for i in range(1, n + 1):
            await download_image(session, i)
    duration = time.time() - start
    print(f"\nПослідовне завантаження {n} фото зайняло {duration} сек.")
    return duration

async def concurrent_download(n: int):
    start = time.time()
    async with aiohttp.ClientSession() as session:
        tasks = [download_image(session, i) for i in range(1, n + 1)]
        await asyncio.gather(*tasks)
    duration = time.time() - start
    print(f"\nКонкурентне завантаження {n} фото зайняло {duration} сек.")
    return duration

async def main():
    os.makedirs(SAVE_DIR, exist_ok=True)

    n = 20

    print("Початок послідовного завантаження...")
    seq_time = await sequential_download(n)

    print("\nПочаток конкурентного завантаження...")
    con_time = await concurrent_download(n)

    print("\nПорівняння:")
    print(f"Послідовне:   {seq_time} сек.")
    print(f"Конкурентне:  {con_time} сек.")

if __name__ == "__main__":
    asyncio.run(main())
