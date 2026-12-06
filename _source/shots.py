import asyncio, sys, os
from playwright.async_api import async_playwright
site, out = sys.argv[1], sys.argv[2]
pages = sys.argv[3:] or ["index", "book", "speaking", "writing", "about", "contact"]
async def main():
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, h in [("d", 1440, 900), ("m", 390, 844)]:
            ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1)
            pg = await ctx.new_page()
            for s in pages:
                await pg.goto(f"file://{site}/{s}.html")
                await pg.wait_for_timeout(600)
                ov = await pg.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                fonts = await pg.evaluate("[document.fonts.check('16px Bricolage'), document.fonts.check('italic 16px Newsreader')]")
                await pg.screenshot(path=f"{out}/{s}-{name}.jpg", full_page=True, type="jpeg", quality=60)
                print(s, name, "overflow:", ov, "fonts:", fonts)
        await b.close()
asyncio.run(main())
