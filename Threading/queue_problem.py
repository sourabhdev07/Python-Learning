import threading
import queue
import time

q = queue.Queue()

def producer():
    for i in range(1, 4):
        # print("order diya:", i)
        print(f"order diya: {i}")
        q.put(i)                  # line me slip lagao
        time.sleep(0.5)
    q.put(None)                   # signal: "ab aur order nahi aayenge"

def consumer():
    while True:
        item = q.get()            # slip aane tak wait karta hai
        if item is None:          # signal mila, band karo
            break
        # print("order bana:", item)
        print(f"order bana: {item}")
        time.sleep(1)

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()
t1.join()
t2.join()