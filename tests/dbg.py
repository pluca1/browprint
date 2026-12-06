import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page()
        await pg.goto("http://localhost:8765/dbg.html")
        await pg.set_input_files("#f","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_function("window.R",timeout=60000)
        print(await pg.evaluate("window.R"))
        await b.close()
asyncio.run(main())
