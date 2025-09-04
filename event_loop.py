import httpx
import asyncio
import requests
import threading
import time

async def read_from_website_async(url):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.status_code


def read_from_website_sync(url):
    response = requests.get(url)
    return response.status_code


websites = [
    "https://www.google.com",
    "https://www.facebook.com",
    "https://www.twitter.com",
    "https://www.instagram.com",
    "https://www.youtube.com",
]


def read_from_websites_sync():
    for website in websites:
        read_from_website_sync(website)

async def read_from_websites_async():
    coroutines = [read_from_website_async(website) for website in websites]
    return await asyncio.gather(*coroutines)

def read_from_websites_with_threads():
    threads = [threading.Thread(target=read_from_website_sync, args=(website,)) for website in websites]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def experiment():
    start_time = time.time()
    read_from_websites_sync()
    end_time = time.time()
    print(f"Time taken for sync: {end_time - start_time} seconds")

    start_time = time.time()
    asyncio.run(read_from_websites_async())
    end_time = time.time()
    print(f"Time taken for async: {end_time - start_time} seconds")

    start_time = time.time()
    read_from_websites_with_threads()
    end_time = time.time()
    print(f"Time taken for threads: {end_time - start_time} seconds")


def main():
    for _ in range(10):
        experiment()

if __name__ == "__main__":
    main()