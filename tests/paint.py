import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        print("checked:",await pg.is_checked("#hascard"))
        await pg.set_input_files("#up","/home/claude/brow/test/cardface.jpg")
        await pg.wait_for_selector("#calib:not([hidden])",timeout=60000);await pg.wait_for_timeout(400)
        # drag dots to card bottom corners: need image->screen mapping; use page eval of internal? approximate via drag inside test later
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/p0.png")
        v=await pg.locator(".view").bounding_box()
        async def drag(x0,y0,x1,y1):
            await pg.mouse.move(v["x"]+x0,v["y"]+y0);await pg.mouse.down();await pg.mouse.move(v["x"]+x1,v["y"]+y1,steps=5);await pg.mouse.up()
        await drag(81.5,247.5,95,234.5);await drag(271.5,246,289,234.5)
        await pg.wait_for_timeout(200)
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/p1.png")
        print("len card:",await pg.text_content("#mlen"))
        await pg.click("#cdone");await pg.wait_for_timeout(600)
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/p2.png")
        print("after:",await pg.text_content("#mlen"),await pg.text_content("#msrc"))
        await pg.click("#newp");print("checked after:",await pg.is_checked("#hascard"),await pg.is_visible("#measured"))
        await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_function("document.getElementById('msrc').textContent.startsWith('Your eyes')",timeout=60000)
        print("new photo:",await pg.text_content("#mlen"),await pg.text_content("#msrc"),await pg.text_content("#snote"))
        print(errs)
        await b.close()
asyncio.run(main())
