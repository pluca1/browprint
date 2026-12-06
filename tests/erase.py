import asyncio
from playwright.async_api import async_playwright
T="/home/claude/brow/test/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2);errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.evaluate("bfDebug.QC.smile=1.1");await pg.uncheck("#hascard")
        await pg.set_input_files("#up",T+"portrait.jpg");await pg.wait_for_selector("#qc:not([hidden])",timeout=60000);await pg.wait_for_timeout(600)
        await pg.locator(".view").screenshot(path=T+"e1.png")
        await pg.check("#erase");await pg.wait_for_timeout(600)
        await pg.locator(".view").screenshot(path=T+"e2.png")
        await pg.uncheck("#full");await pg.wait_for_timeout(400)
        await pg.locator(".view").screenshot(path=T+"e3.png")
        # raw erased image crop for close inspection
        await pg.evaluate("""()=>{const S=bfDebug.S;S.cols[S.col]=['x',[255,255,255],''];}""")
        print(errs);await b.close()
asyncio.run(main())
