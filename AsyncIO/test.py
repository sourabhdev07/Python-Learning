import asyncio

    
# async def display():
#     # await asyncio.sleep(10)
#     # print("display")
#     return 10
    
# result = display()
# print(result)

# Source - https://stackoverflow.com/a/74198751
# Posted by Super Kai - Kazuya Ito, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-19, License - CC BY-SA 4.0

async def test():
    # print("test")
    return "test-1"


async def main():
    
    result = await test() # Here
    print(result)

# asyncio.run(main())


    
async def details():
    await asyncio.sleep(2)
    print("details")    
        
async def task():
    print("starting")
    await asyncio.sleep(1)
    print("wait")
    
    # await display()
    # await details()
    
    result = await asyncio.gather(
        task(),
        details()
    )
    
    print("result",result)
    
    
asyncio.run(task())  



# import asyncio 

# async def fetch():
#     await asyncio.sleep(2)
#     return "data"

# async def main():
#     res1 = await asyncio.create_task(fetch())
#     res2 = await asyncio.create_task(fetch())
#     print(res1, res2)

# asyncio.run(main())

# import asyncio
# import time 

# async def fetch_api(name, delay):
#     await asyncio.sleep(delay)       # Non-blocking I/O simulation
#     return f"{name} ({delay}s)"

# async def main():
    
#     start = time.time()
    
#     # 1. create_task: Background mein schedule (concurrent)
#     t1 = asyncio.create_task(fetch_api("Auth", 2))
#     t2 = asyncio.create_task(fetch_api("Profile", 1))
#     print(await t1)
#     print(await t2)
#     # print(await t1, await t2)        # Output: Auth (2s) Profile (1s)
    
#     end = time.time()
#     elapsed_time = end - start
#     print(f"Print execution - {elapsed_time:.2f}")

#     # # 2. gather: Submission order preserve karta hai
#     # res = await asyncio.gather(fetch_api("A", 2), fetch_api("B", 1))
#     # print(res)                       # Output: ['A (2s)', 'B (1s)']

#     # # 3. as_completed: Jo pehle finish ho, wo pehle milega
#     # tasks = [asyncio.create_task(fetch_api("Slow", 2)), asyncio.create_task(fetch_api("Fast", 1))]
#     # for completed in asyncio.as_completed(tasks):
#     #     print(await completed)         # Pehle 'Fast (1s)', phir 'Slow (2s)'

#     # # 4. wait: FIRST_COMPLETED se sirf pehle khatam hone wale tak ruko
#     # t_set = {asyncio.create_task(fetch_api("X", 2)), asyncio.create_task(fetch_api("Y", 1))}
#     # done, pending = await asyncio.wait(t_set, return_when=asyncio.FIRST_COMPLETED)
#     # print(len(done), len(pending))   # Output: 1 1

asyncio.run(main())
  


    
