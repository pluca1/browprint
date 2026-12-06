import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.screenshot(path="/home/claude/brow/test/c0.png",full_page=True)
        await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_selector("#calib:not([hidden])",timeout=60000)
        await pg.wait_for_timeout(500)
        print("calib", await pg.text_content("#mlen"), await pg.text_content("#msrc"))
        await pg.locator("#work").screenshot(path="/home/claude/brow/test/c1.png")
        box=await pg.locator("#cv").bounding_box()
        await pg.mouse.move(box["x"]+box["width"]*0.5,box["y"]+box["height"]*0.3);await pg.mouse.down();await pg.mouse.move(box["x"]+box["width"]*0.5,box["y"]+box["height"]*0.25,steps=4);await pg.mouse.up()
        await pg.click("#cdone");await pg.wait_for_timeout(300)
        print("done", await pg.text_content("#mlen"), await pg.text_content("#msrc"), await pg.is_hidden("#calib"))
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/c2.png")
        await pg.click("[data-s=card]");await pg.wait_for_timeout(300);await pg.click("#cskip")
        print("skip", await pg.text_content("#msrc"));print(errs)
        await b.close()
asyncio.run(main())
