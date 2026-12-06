import asyncio
from playwright.async_api import async_playwright
T="/home/claude/brow/test/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.evaluate("bfDebug.QC.smile=1.1")
        await pg.uncheck("#hascard");print("btn:",await pg.text_content("#uptxt"))
        await pg.set_input_files("#up",T+"portrait.jpg");await pg.wait_for_selector("#qc:not([hidden])",timeout=60000);await pg.wait_for_timeout(300)
        print("single:",await pg.text_content("#qch"),await pg.text_content("#msrc"))
        await pg.click("#newp");await pg.check("#hascard")
        await pg.set_input_files("#up",T+"cardface.jpg");await pg.wait_for_selector("#calib:not([hidden])",timeout=60000)
        await pg.click("#cdone");await pg.wait_for_timeout(200);await pg.click("#use1");await pg.wait_for_timeout(300)
        print("use1:",await pg.text_content("#msrc"),await pg.is_hidden("#next2"))
        await pg.click("#newp");print("measured note shown:",await pg.is_visible("#measured"),"btn:",await pg.text_content("#uptxt"))
        await pg.set_input_files("#up",T+"portrait.jpg");await pg.wait_for_timeout(2500)
        print("reuse ruler:",await pg.text_content("#qch"),await pg.text_content("#msrc"))
        print(errs);await b.close()
asyncio.run(main())
