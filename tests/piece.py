import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
        await ctx.grant_permissions(["clipboard-read","clipboard-write"],origin="http://localhost:8765")
        pg=await ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html#maker")
        await pg.uncheck("#hascard")
        await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
        await pg.wait_for_function("document.getElementById('shade').textContent.startsWith('Your brows')",timeout=60000)
        await pg.click("[data-v=stencil]");await pg.wait_for_timeout(400)
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/w1.png")
        await pg.click("#cp");await pg.wait_for_timeout(400)
        open("/home/claude/brow/test/sheet2.svg","w").write(await pg.evaluate("navigator.clipboard.readText()"))
        await pg.evaluate("document.querySelector('.view').style.position='static'")
        await pg.locator(".why").screenshot(path="/home/claude/brow/test/w2.png")
        print(errs);await b.close()
asyncio.run(main())
