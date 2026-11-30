import tracemalloc

tracemalloc.start()

a = []

def track_data():
    data = [0] * 100
    a.append(data)
    

track_data()    
track_data()    
track_data()    
    

current, peak = tracemalloc.get_traced_memory()

print("Current memory:", current)
print("Peak memory:", peak)

tracemalloc.stop()