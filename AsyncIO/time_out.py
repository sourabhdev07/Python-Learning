# suppose ek api 20 sec laga rhi h response dene me too 
# or agr tum chahte ho ki 5 sec me agr response nhi aata too api request cancel ho jaye 

# Isliye 2 concept aaye - 

# 1. asyncio.wait_for()
# 2. asyncio.timeout()

import asyncio

## ====> wait_for

# async def fetch_data():
#     print("fetching data")
#     await asyncio.sleep(10)
#     return "data received"

# async def main():
#     try:
#         result = await asyncio.wait_for(
#             fetch_data(),
#             timeout=2
#         )
        
#         print(result)
        
#     except TimeoutError:
        
#         print("time out")

#====> timeout()

# async def fetch_data():
#     print("file download start")
    
#     await asyncio.sleep(3)
    
#     return "file downloaded"

# async def main():
    
#  try:
    
#     async with asyncio.timeout(5):
#         result = await fetch_data()
#         print(result)
        
#  except asyncio.TimeoutError:
#         print("timeout occurred!")


#===== Practice Question ======


# Problem: Multi-Service Data Fetcher

# Create three asynchronous services:
# - fetch_users() – 2 seconds
# - fetch_products() – 4 seconds
# - fetch_orders() – 1 second
# Requirements:
# 1. Execute all three concurrently.
# 2. Use asyncio.create_task().
# 3. Use asyncio.wait_for() with a 3-second timeout.
# 4. Handle exceptions independently.
# 5. Use asyncio.gather() to collect results.
# 6. Use finally to print "All requests processed".
# 7. Calculate total execution time.

import time

async def fetch_users():
    
    print("fetching users data.....")
    await asyncio.sleep(2)
    return "user data"
    
async def fetch_products():
    
    print("fetching products data.....")    
    await asyncio.sleep(4)
    return 'product data'
    
async def fetch_orders():
    
    print("fetching orders data.....")  
    await asyncio.sleep(1)  
    return "order data"
    
    
async def fetch_data(fn): 
  
    try:
        return await asyncio.wait_for(fn , timeout=3)
    except TimeoutError:
        return "Time out !!"
    except Exception as e:
        return f"Error - {e}"
        

async def main():
    start_time = time.perf_counter()
     
    
    try:
        task = [
                asyncio.create_task(fetch_users()),
                asyncio.create_task(fetch_products()),
                asyncio.create_task(fetch_orders())
            ] 
        results = await asyncio.gather(*(fetch_data(t) for t in task))
        print("\n------ API RESULTS ------")
        for result in results:
            print(result)
    finally:
        print("All requests processed")
        end_time = time.perf_counter()
        print(f"Total Execution Time: {end_time - start_time:.2f} seconds")
        
            

        
    

asyncio.run(main())