import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.evaluate("localStorage.clear()");await pg.reload()
        await pg.uncheck("#hascard")
        await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_function("document.getElementById('shade').textContent.startsWith('Your brows')",timeout=60000)
        await pg.click("#scanbtn");await pg.wait_for_timeout(1000)
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/q1.png")
        await pg.wait_for_selector("#scanres:not([hidden])",timeout=8000)
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/q2.png")
        await pg.locator("#scanres").screenshot(path="/home/claude/brow/test/q3.png")
        print(await pg.text_content("#rdl"))
        await pg.click("#rtry");await pg.wait_for_timeout(400)
        print(await pg.text_content("#sname"),await pg.text_content("#o-gap"),await pg.is_hidden("#scanres"))
        print(errs);await b.close()
asyncio.run(main())
