import sys, asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        await ctx.grant_permissions(["clipboard-read","clipboard-write"], origin="http://localhost:8765")
        pg = await ctx.new_page()
        logs = []
        pg.on("console", lambda m: logs.append(m.type + ": " + m.text))
        pg.on("pageerror", lambda e: logs.append("PAGEERROR: " + str(e)))
        await pg.goto("http://localhost:8765/index.html")
        await pg.screenshot(path="/home/claude/brow/test/s0.png")
        await pg.set_input_files("#up", "/home/claude/brow/test/portrait.jpg")
        for _ in range(60):
            await pg.wait_for_timeout(1000)
            t = await pg.text_content("#chip")
            if not t:
                break
        print("chip:", await pg.text_content("#chip"))
        print("len:", await pg.text_content("#mlen"), "h:", await pg.text_content("#mh"), "gap:", await pg.text_content("#mgap"), "src:", await pg.text_content("#msrc"))
        await pg.screenshot(path="/home/claude/brow/test/s1.png")
        await pg.click("#next"); await pg.click("#next")
        await pg.click("[data-v=stencil]")
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/s2.png")
        await pg.click("[data-v=points]")
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/s3.png")
        await pg.click("#cp"); await pg.wait_for_timeout(500)
        svg = await pg.evaluate("navigator.clipboard.readText()")
        open("/home/claude/brow/test/sheet.svg","w").write(svg)
        print("dlmsg:", await pg.text_content("#dlmsg"))
        await pg.click("[data-v=look]")
        await pg.locator(".view").screenshot(path="/home/claude/brow/test/s5.png")
        await pg.screenshot(path="/home/claude/brow/test/s4.png", full_page=True)
        print("\n".join(l for l in logs if "error" in l.lower() and "404" not in l)[:2000])
        await b.close()

asyncio.run(main())
