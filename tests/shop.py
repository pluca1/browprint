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
        await pg.click("#toshop");await pg.wait_for_timeout(900)
        await pg.click("[data-a=kDay]");await pg.click("[data-a=club]");await pg.click("[data-a=tweezers]")
        await pg.click("#pc-tweezers .step button:last-child")
        print(await pg.text_content("#otot"),"|",await pg.text_content("#orep"))
        await pg.screenshot(path="/home/claude/brow/test/h1.png",full_page=True)
        await pg.click("#pc-pencil .more");await pg.wait_for_timeout(400)
        await pg.screenshot(path="/home/claude/brow/test/h2.png")
        await pg.click("#pdx");await pg.click("#order");await pg.wait_for_timeout(500)
        print(await pg.text_content("#odl"))
        print(errs);await b.close()
asyncio.run(main())
