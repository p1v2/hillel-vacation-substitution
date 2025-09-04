import threading
import time

counter = 0

def increment():
    global counter

    for _ in range(100000):
        tmp = counter # 1
        time.sleep(0.000001)
        counter = tmp + 1 # 2

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()

t1.join()
t2.join()

print(f"Counter value: {counter}")

