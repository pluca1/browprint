import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.uncheck("#hascard")
        await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_function("document.getElementById('shade').textContent.startsWith('Your brows')",timeout=60000)
        await pg.click("[data-p='2']")
        await pg.click(".step[data-k=pack] button:last-child")
        await pg.click(".step[data-k=pencil] button:last-child")
        await pg.click(".step[data-k=wipes] button:last-child");await pg.click(".step[data-k=wipes] button:last-child")
        await pg.click(".step[data-k=tweezers] button:last-child")
        print(await pg.text_content("#otot"),"|",await pg.text_content("#orep"),"|",await pg.text_content("#order"))
        await pg.click("#order");await pg.wait_for_timeout(500)
        print(await pg.text_content("#odl"))
        await pg.evaluate("window.scrollTo(0,0)")
        await pg.evaluate("document.querySelector('.view').style.position='static'")
        await pg.locator("#tools > .panel:last-child").screenshot(path="/home/claude/brow/test/o2.png")
        print(errs);await b.close()
asyncio.run(main())
