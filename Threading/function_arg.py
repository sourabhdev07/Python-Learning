import threading
import time

def download(name, seconds):
    print(name, "start")
    time.sleep(seconds)
    print(name, "done")
    
    
# t1 = threading.Thread(target=download, args=("A" , 2))
# t2 = threading.Thread(target=download, args=("B" , 3)) 

# t1.start()
# t2.start()


# t1.join()
# t2.join()
# print("all file downloaded successfully!!")   


thread_list = []

for name in ["A" , "B" , "C" , "D"]:
    t = threading.Thread(target=download, args=(name , 2))
    thread_list.append(t)
    t.start()
    
    
for t in thread_list:
    t.join()
    
print("sab done")        