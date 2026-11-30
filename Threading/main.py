# import threading
# import time

# def download(name, seconds):
#     print(f"{name} start")
#     time.sleep(seconds)          # I/O wait: GIL chhod deta hai
#     print(f"{name} done")

# t1 = threading.Thread(target=download, args=("File-A", 2))
# t2 = threading.Thread(target=download, args=("File-B", 4))
# t3 = threading.Thread(target=download, args=("File-c", 10))

# t1.start()   # thread chalu
# t2.start()
# t3.start()

# t1.join()    # main thread yahan wait karega jab tak t1 khatam na ho
# t2.join()
# t3.join()

# print("Sab done")



#====== Example-2 ======


# import threading
# import time

# def test_method():
#     print("Method started executing.....")
#     time.sleep(3)
#     print("Method executed successfully.")

# if __name__ == "__main__":
#     thread = threading.Thread(target=test_method) # Create a thread

#     print("Starting a thread.")
#     thread.start() # Start the thread
#     thread.join()
#     print("Thread Finished.")
    
    
    
# Create a thread and pass positional arguments
import threading

def print_values(a, b, c):
    print(f"a: {a}, b: {b}, c: {c}")

thread = threading.Thread(target=print_values, args=(1, 2, 3))
thread.start()
# thread.join()

# Create a thread and pass keyword arguments
def print_values(x, y, z):
    print(f"x: {x}, y: {y}, z: {z}")

thread = threading.Thread(target=print_values, kwargs={'x': 10, 'y': 20, 'z': 30})
thread.start()
# thread.join()    