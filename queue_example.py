from multiprocessing import Queue, Process
import time
from random import randint


q = Queue()


def sender(queue):
    number = randint(1, 100)
    print(f"Sender: Sending number {number}")
    queue.put(number)

def receiver(queue):
    while True:
        number = queue.get()
        print(f"Receiver: Received number {number}")
        time.sleep(1)


if __name__ == "__main__":
    receiver_process = Process(target=receiver, args=(q,))
    receiver_process.start()

    for i in range(100):
        sender_process = Process(target=sender, args=(q,))
        sender_process.start()
        sender_process.join()

    time.sleep(60)
    receiver_process.terminate()
    print("Receiver process terminated")
