import asyncio 

# async def fetch_data():
    
#     print("fetching data from server ....")
    
#     await asyncio.sleep(2)
    
#     raise ValueError("Something went wrong")

# async def main():
    
#     try:
#         await fetch_data()
#     except ValueError as e:
#         print("Error-message" , e)
        
#     print("Program running continue")       




# second code inside the async function 

# async def fetch_data():    
#     try:        
#         print("Fetching data ....")
        
#         await asyncio.sleep(2)
        
#         raise ValueError("Someting went wwrong !")
    
#     except ValueError as e:
#         print("error" , e)
        
    
#     print("task Completed")      
    
    
    
# async def main():    
#     await fetch_data()    



## try catch with gather()


async def task1():
    print("task 1 start")
    await asyncio.sleep(2)
    print("task 1 completed")
async def task2():
    print("task 2 start")
    await asyncio.sleep(1)
    raise ValueError("task 2 comes error")
async def task3():
    print("task 3 start")
    await asyncio.sleep(3)
    print("task 3 completed")
    
# async def main():
#     try:
        
#         result = await asyncio.gather(
#             task1(),
#             task2(),
#             task3()
#         )    
        
#         print(result)
#     except ValueError as e:
#         print("main error" , e)


## with return_exception = true

async def main():
    
    results = await asyncio.gather(
        task1(),
        task2(),
        task3(),
        return_exceptions=True
    )
          
          
    for result in results:
         if isinstance(result , Exception):
             print("Error" , result)
         else:
             print("success", result)            

 
asyncio.run(main())    
         