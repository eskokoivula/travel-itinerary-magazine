import asyncio, os
from playwright.async_api import async_playwright

async def main():
    html = os.path.abspath("riviera-v3.html")
    pdf = os.path.abspath("KATTO-AUKI-v3.pdf")
    png_dir = os.path.abspath("screenshots")
    os.makedirs(png_dir, exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 794, "height": 1123})
        await page.goto(f"file://{html}", wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.wait_for_timeout(3000)

        # PDF
        await page.pdf(
            path=pdf,
            width="210mm",
            height="297mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
        )
        print(f"PDF: {pdf}")

        # Screenshots per page
        pages = await page.query_selector_all(".page")
        for i, pg in enumerate(pages):
            path = os.path.join(png_dir, f"S{i+1:02d}.png")
            await pg.screenshot(path=path)
            print(f"  {path}")

        await browser.close()

asyncio.run(main())
