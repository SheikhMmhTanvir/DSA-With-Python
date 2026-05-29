import aiohttp  #for handling request and response
import asyncio # Asynchronus oparetion

async def fetch(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data= await response.text()
            print(f"Fetched {url}")
            return data
# async def main():
#     await asyncio.gather(
#         fetch("https://iiuc.ac.bd"),
#         fetch("https://python.org"),
#         fetch("https://python.org"),
#         fetch("https://github.com"),
#         fetch("https://google.com"),
#         fetch("https://stackoverflow.com"),
#         fetch("https://wikipedia.org"),
#         fetch("https://openai.com"),
#         fetch("https://microsoft.com"),
#         fetch("https://amazon.com"),
#         fetch("https://facebook.com"),
#         fetch("https://iiuc.ac.bd")
#     )

# asyncio.run(main())



print("Sequential ")


async def main():
    
    await fetch("https://iiuc.ac.bd"),
    await fetch("https://python.org"),
    await fetch("https://python.org"),
    await fetch("https://github.com"),
    await fetch("https://google.com"),
    await fetch("https://stackoverflow.com"),
    await fetch("https://wikipedia.org"),
    await fetch("https://openai.com"),
    await fetch("https://microsoft.com"),
    await fetch("https://amazon.com"),
    await fetch("https://facebook.com"),
asyncio.run(main())