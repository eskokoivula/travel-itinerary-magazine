import asyncio, os
from playwright.async_api import async_playwright

async def main():
    html = os.path.abspath("riviera-v3.html")
    pdf = os.path.abspath("KATTO-AUKI-PRINT-BLEED.pdf")

    # A4 + 3mm bleed per side = 216mm x 303mm
    # We scale the page slightly larger and let content overflow into bleed area

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            args=['--font-render-hinting=none']
        )
        # Viewport at 300dpi equivalent for A4+bleed
        page = await browser.new_page(
            viewport={"width": 816, "height": 1145},  # 216mm x 303mm @ 96dpi
        )

        # Inject bleed styles: expand page size and add crop marks
        await page.goto(f"file://{html}", wait_until="networkidle")

        await page.evaluate("""() => {
            // Override @page and .page to include 3mm bleed
            const style = document.createElement('style');
            style.textContent = `
                @page { size: 216mm 303mm !important; margin: 0 !important; }
                .page {
                    width: 216mm !important;
                    height: 303mm !important;
                    padding-left: calc(var(--bleed, 3mm));
                    padding-right: calc(var(--bleed, 3mm));
                    padding-top: calc(var(--bleed, 3mm));
                    padding-bottom: calc(var(--bleed, 3mm));
                    position: relative;
                }
                /* Full bleed images extend into bleed area */
                .hero-full {
                    inset: -3mm !important;
                    width: calc(100% + 6mm) !important;
                    height: calc(100% + 6mm) !important;
                }
                /* Crop marks */
                .page::before {
                    content: '';
                    position: absolute;
                    top: 3mm; left: 0; width: 2mm; height: 0.3px;
                    background: #000;
                    z-index: 999;
                }
                .page::after {
                    content: '';
                    position: absolute;
                    top: 0; left: 3mm; width: 0.3px; height: 2mm;
                    background: #000;
                    z-index: 999;
                }
            `;
            document.head.appendChild(style);
        }""")

        await page.evaluate("() => document.fonts.ready")
        await page.wait_for_timeout(4000)

        await page.pdf(
            path=pdf,
            width="216mm",
            height="303mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            tagged=True,
        )
        await browser.close()
        size_mb = os.path.getsize(pdf) / (1024*1024)
        print(f"PDF: {pdf}")
        print(f"Size: {size_mb:.1f} MB")
        print(f"Page size: 216mm x 303mm (A4 + 3mm bleed)")
        print(f"Trim size: 210mm x 297mm")
        print(f"Bleed: 3mm per side")

asyncio.run(main())
