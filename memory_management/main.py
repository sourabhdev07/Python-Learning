import sys
import gc

data = [10, 20, 30]
gc.disable()
print(sys.getrefcount(data))
print(gc.isenabled())





a = [1,2]
b = [2, 3]
a.append(b)
b.append(a)

# del a
# del b

collected = gc.collect()
print("sys count",sys.getrefcount(a))
print("Collected objects:", collected)  
print("gc.get_threshold() objects:", gc.get_threshold())  
print("gc.get_count() objects:", gc.get_count())  





#======Example of circular reference ======

# import gc

# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.friend = None

# s1 = Student("Rahul")
# s2 = Student("Aman")

# s1.friend = s2
# s2.friend = s1

# del s1
# del s2

# print(gc.collect())


# ==== another example == 

import gc
import weakref

gc.disable()  # Turn off cyclic GC; reference counting STILL works


class Node:

  def __init__(self, name):
    self.name = name
    self.partner = None

  def __del__(self):
    print(f"Deleted: {self.name}")


# 1. Normal object (No cycle) -> Freed IMMEDIATELY when deleted
a = Node("Normal_Node")
del a  # Reference count drops to 0 -> Prints: "Deleted: Normal_Node"

# 2. Circular reference -> STAYS in memory while gc is disabled
x = Node("Cycle_X")
y = Node("Cycle_Y")
x.partner = y
y.partner = x

# Track x without increasing its reference count
tracker = weakref.ref(x)

# del x, y  # Variables are gone, yet __del__ does NOT run!
print("Is Cycle_X still alive?", tracker() is not None)  # True (leaked!)

# 3. Manually running cyclic GC cleans up the trapped loop
gc.collect()  # Prints: "Deleted: Cycle_X" and "Deleted: Cycle_Y"
print("Is Cycle_X still alive now?", tracker() is not None)  # False


# collected = gc.collect()
# print("sys count",sys.getrefcount(a))
# print("Collected objects:", collected)  
# print("gc.get_threshold() objects:", gc.get_threshold())  
# print("gc.get_count() objects:", gc.get_count())  