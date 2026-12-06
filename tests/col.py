import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for vw,vh,tag in [(390,844,'m'),(1280,800,'d')]:
            pg=await b.new_page(viewport={"width":vw,"height":vh},device_scale_factor=2 if tag=='m' else 1)
            errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            await pg.goto("http://localhost:8765/index.html")
            await pg.uncheck("#hascard")
            await pg.set_input_files("#up","/home/claude/brow/test/portrait.jpg")
            await pg.wait_for_function("document.getElementById('shade').textContent.startsWith('Your brows')",timeout=60000)
            await pg.wait_for_timeout(500)
            print(tag,await pg.text_content("#shade"),await pg.text_content("#mgap"))
            print(await pg.evaluate("[...document.querySelectorAll('#sw button')].map(b=>b.style.background).join(' | ')"))
            await pg.screenshot(path=f"/home/claude/brow/test/k_{tag}0.png")
            await pg.evaluate("window.scrollTo(0,1400)");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"/home/claude/brow/test/k_{tag}1.png")
            # eyedropper on hair
            await pg.click("#drop");await pg.wait_for_timeout(600)
            box=await pg.locator("#cv").bounding_box()
            await pg.mouse.click(box["x"]+box["width"]*0.5,box["y"]+box["height"]*0.06)
            await pg.wait_for_timeout(300)
            print(tag,"pick:",await pg.text_content("#shade"));print(errs)
            await pg.close()
        await b.close()
asyncio.run(main())
