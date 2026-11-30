import threading
import time

counter = 0                  # shared variable (heap me)
lock = threading.Lock()

def increment():
    global counter
    # lock = threading.Lock()  # same work karega no change output = 1 hi aayega     
    with lock: 
        temp = counter           # step 1: value padho
        time.sleep(0.001)        # thoda sa gap (doosra thread beech me aa sakta hai)
        counter = temp + 1       # step 2: nayi value likho

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()
t1.join()
t2.join()

print(counter)               # expected 2, lekin aata hai 1

