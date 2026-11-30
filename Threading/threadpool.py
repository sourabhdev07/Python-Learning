from concurrent.futures import ThreadPoolExecutor
import time


def download(*args):
    time.sleep(2)
    return f"{args} Done !!"



with ThreadPoolExecutor(max_workers=3) as executer:
    f1 = executer.submit(download, "A", "C")
    f2 = executer.submit(download, "B")

print(f1.result())
print(f2.result())


# with ThreadPoolExecutor(max_workers=3) as pool:
#     result = pool.map(download , ['A','B', 'C','D'])
    
    
# for r in result:
#     print(r)    

