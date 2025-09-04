import requests
import time
import threading
from multiprocessing import Process

websites = [
    "https://www.google.com",
    "https://www.facebook.com",
    "https://www.twitter.com",
    "https://www.instagram.com",
    "https://www.youtube.com",
]

def get_website(website):
    response = requests.get(website)
    return response.status_code

def get_website_sequential():
    start_time = time.time()
    for website in websites:
        get_website(website)
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")

def get_website_with_threads():
    start_time = time.time()
    threads = []
    for website in websites:
        t = threading.Thread(target=get_website, args=(website,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")

def get_website_with_processes():
    start_time = time.time()
    processes = []
    for website in websites:
        p = Process(target=get_website, args=(website,))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    end_time = time.time()
    print(f"Time taken: {end_time - start_time} seconds")


def cpu_bound_task():
    for _ in range(100_000_000):
        pass

def cpu_bound_task_sequential():
    start_time = time.time()
    for _ in range(5):
        cpu_bound_task()
    end_time = time.time()
    print(f"Time taken for sequential: {end_time - start_time} seconds")


def cpu_bound_task_with_threads():
    start_time = time.time()
    threads = []
    for _ in range(5):
        t = threading.Thread(target=cpu_bound_task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    end_time = time.time()
    print(f"Time taken for threads: {end_time - start_time} seconds")

def cpu_bound_task_with_processes():
    start_time = time.time()
    processes = []
    for _ in range(5):
        p = Process(target=cpu_bound_task)
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    end_time = time.time()
    print(f"Time taken for processes: {end_time - start_time} seconds")

