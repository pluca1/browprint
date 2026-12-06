import asyncio
from playwright.async_api import async_playwright
T="/home/claude/brow/test/"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.screenshot(path=T+"t0.png",full_page=False)
        print("live1 hidden",await pg.is_hidden("#live1"),"| btn:",await pg.text_content("#uptxt"))
        await pg.set_input_files("#up",T+"cardface.jpg")
        await pg.wait_for_selector("#qc:not([hidden])",timeout=60000);await pg.wait_for_timeout(300)
        print("Q1:",await pg.text_content("#qch"),"|",(await pg.inner_text("#qcl")).replace("\n"," / "))
        await pg.locator("#qc").screenshot(path=T+"t1.png")
        await pg.click("#qany");await pg.wait_for_selector("#calib:not([hidden])")
        await pg.click("#cdone");await pg.wait_for_timeout(300)
        print("card scale:",await pg.text_content("#mlen"),await pg.text_content("#msrc"))
        print("next2 visible:",await pg.is_visible("#next2"),"|",await pg.text_content("#n2t"))
        await pg.locator("#next2").screenshot(path=T+"t2.png")
        # photo 2: pass path with smile check relaxed
        await pg.evaluate("bfDebug.QC.smile=1.1")
        await pg.set_input_files("#up2",T+"portrait.jpg")
        await pg.wait_for_function("document.querySelector('#qch').textContent.startsWith('Photo 2')",timeout=60000);await pg.wait_for_timeout(400)
        print("Q2:",await pg.text_content("#qch"),"|",(await pg.inner_text("#qcl")).replace("\n"," / "))
        print("ruler scale:",await pg.text_content("#mlen"),await pg.text_content("#msrc"),await pg.evaluate("bfDebug.S.scale"))
        await pg.screenshot(path=T+"t3.png")
        # photo 2 retake with rolled head
        await pg.set_input_files("#up2",T+"pose_roll.jpg")
        await pg.wait_for_timeout(1500)
        print("Q3:",await pg.text_content("#qch"),"|",(await pg.inner_text("#qcl")).replace("\n"," / ")[:200])
        await pg.locator("#qc").screenshot(path=T+"t4.png")
        print(errs);await b.close()
asyncio.run(main())
