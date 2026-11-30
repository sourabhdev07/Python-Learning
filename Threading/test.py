import threading
import time

def kaam():
    time.sleep(2)
    print("kaam done")

# t = threading.Thread(target=kaam)   # sirf object bana, abhi kuch chala nahi
# t.start()                            # ab thread chalu hua
# print("main aage badh gaya")



t = threading.Thread(target=kaam)
t.start()
t.join()                             # yahan ruk jao jab tak t khatam na ho
print("ab main aage badha")

## when we :- file download k baad hi usse process kerna hai 
## with asyncio :- asyncio.to_thread(function_name)