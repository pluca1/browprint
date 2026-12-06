import asyncio
from playwright.async_api import async_playwright
T="/home/claude/brow/test/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream","--use-file-for-fake-video-capture="+T+"cam.y4m"])
        ctx=await b.new_context(viewport={"width":390,"height":844},device_scale_factor=2,permissions=["camera"])
        pg=await ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.click("#live1");await pg.wait_for_selector("#cam:not([hidden])");await pg.wait_for_timeout(2500)
        print("tip (smile on):",await pg.text_content("#camtip"),await pg.get_attribute("#cam","class"))
        await pg.screenshot(path=T+"l1.png")
        await pg.evaluate("bfDebug.QC.smile=1.1")
        await pg.wait_for_selector("#cam",state="hidden",timeout=15000)
        await pg.wait_for_timeout(800)
        print("after snap:",await pg.text_content("#qch"),await pg.is_visible("#calib"))
        print(errs);await b.close()
asyncio.run(main())
