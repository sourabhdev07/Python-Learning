import asyncio

# async def download_file():
#     print("Download start")
    
#     await asyncio.sleep(5)
    
#     print("Download Completed")


# async def main():
    
#     task = asyncio.create_task(download_file())
    
#     await asyncio.sleep(2)
    
#     task.cancel()
    
#     print("cancellation requested")
    
#     try:
#         await task
        
#     except asyncio.CancelledError:
#         print("Download Cancelled")



##### === except in async function =======


# async def download_file():
    
#     try:
#         print("file start downloading...")
#         await asyncio.sleep(10)
#     except asyncio.CancelledError:
#         print("file cancelled requested")
#         raise
    
# async def main():
    
#     task = asyncio.create_task(download_file())
    
#     await asyncio.sleep(2)
    
#     task.cancel()
    
#     try:
        
#         await task
        
#     except asyncio.CancelledError:
#         print("task closed/cancelled") 



#======= using finally ===== 


async def file_download():
        
       try:
            print("download start")
            await asyncio.sleep(5)
       finally:
           print("file closed")
           
async def main():
    
    task = asyncio.create_task(file_download())
    
    await asyncio.sleep(2)
    
    print(task.cancelled())
    task.cancel()
   
    
    print(task.cancelling())
    
    try:
        
        
        await task
    except asyncio.CancelledError:
        
        print("file operation done")
        # print("try-1", task.cancelled()) 
    
    print("is-cancel", task.cancelled())    
        
          
                  
        
asyncio.run(main())       
        