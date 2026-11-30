import threading
import time

refcount = 1
lock = threading.Lock()


# --- 1. BINA LOCK KE (Race Condition dikhegi) ---
def bina_lock():
  global refcount
  for _ in range(1000):
    temp = refcount  # Step 1: Value padhi
    time.sleep(0.00001)  # Python yahan dusre thread ko switch kar dega
    refcount = temp + 1  # Step 2: Purani value pe +1 likh diya


t1 = threading.Thread(target=bina_lock)
t2 = threading.Thread(target=bina_lock)
t1.start()
t2.start()
t1.join()
t2.join()

print("Bina Lock ke refcount:", refcount)
# Hona chahiye: 2001, par aayega ~1005 se 1300 ke beech!

# --- 2. LOCK KE SAATH (Safe) ---
refcount = 1


def lock_ke_saath():
  global refcount
  for _ in range(1000):
    with lock:
      temp = refcount
      time.sleep(0.00001)
      refcount = temp + 1


t1 = threading.Thread(target=lock_ke_saath)
t2 = threading.Thread(target=lock_ke_saath)
t1.start()
t2.start()
t1.join()
t2.join()

print("Lock ke saath refcount:", refcount)
# Exact aayega: 2001!