import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":390,"height":844})
        errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append("c:"+m.text))
        await pg.goto("http://localhost:8765/index.html")
        await pg.set_input_files("#up","/home/claude/brow/test/cardface.jpg")
        await pg.wait_for_timeout(8000)
        print(await pg.text_content("#chip"),await pg.evaluate("[document.querySelector('#qc').hidden,document.querySelector('#qc').className]"))
        print(errs);await b.close()
asyncio.run(main())
