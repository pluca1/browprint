import asyncio,base64
from playwright.async_api import async_playwright
T="/home/claude/brow/test/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.evaluate("bfDebug.QC.smile=1.1");await pg.uncheck("#hascard")
        await pg.set_input_files("#up",T+"portrait.jpg");await pg.wait_for_selector("#qc:not([hidden])",timeout=60000);await pg.wait_for_timeout(600)
        u=await pg.evaluate("bfDebug.noBrows().toDataURL('image/png')")
        open(T+"nb.png","wb").write(base64.b64decode(u.split(',')[1]))
        await pg.check("#erase");await pg.wait_for_timeout(500);await pg.locator(".view").screenshot(path=T+"e2.png")
        print(errs);await b.close()
asyncio.run(main())
