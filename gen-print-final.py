import asyncio, os
from playwright.async_api import async_playwright

async def main():
    html = os.path.abspath("riviera-v3-bleed.html")
    pdf_vector = os.path.abspath("KATTO-AUKI-PRINT-v2.pdf")
    pdf_bleed = os.path.abspath("KATTO-AUKI-BLEED-v2.pdf")

    async with async_playwright() as p:
        browser = await p.chromium.launch(args=['--font-render-hinting=none'])

        # 1. Vector font version (trim size)
        page = await browser.new_page(viewport={"width": 794, "height": 1123})
        await page.goto(f"file://{html}", wait_until="networkidle")
        await page.evaluate("() => document.fonts.ready")
        await page.wait_for_timeout(4000)

        await page.pdf(
            path=pdf_vector,
            width="210mm",
            height="297mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            tagged=True,
        )
        size1 = os.path.getsize(pdf_vector) / (1024*1024)
        print(f"TRIM PDF: {pdf_vector} ({size1:.1f} MB)")

        # 2. Bleed version (216mm x 303mm = A4 + 3mm per side)
        await page.close()
        page2 = await browser.new_page(viewport={"width": 816, "height": 1145})
        await page2.goto(f"file://{html}", wait_until="networkidle")

        # Inject bleed overrides + crop marks
        await page2.evaluate("""() => {
            const style = document.createElement('style');
            style.textContent = `
                @page { size: 216mm 303mm !important; margin: 0 !important; }
                .page {
                    width: 216mm !important;
                    height: 303mm !important;
                    padding: 3mm;
                    position: relative;
                }
                .hero-full {
                    inset: -3mm !important;
                    width: calc(100% + 6mm) !important;
                    height: calc(100% + 6mm) !important;
                }
                /* Crop marks at all four corners */
                .page::before, .page::after {
                    content: '';
                    position: absolute;
                    z-index: 9999;
                }
                /* Top-left corner */
                .page::before {
                    top: 3mm; left: 0; width: 2.5mm; height: 0;
                    border-top: 0.25pt solid #000;
                    box-shadow:
                        0 0 0 0 #000,
                        3mm -3mm 0 0 transparent;
                }
                .page::after {
                    top: 0; left: 3mm; width: 0; height: 2.5mm;
                    border-left: 0.25pt solid #000;
                }
            `;
            document.head.appendChild(style);

            // Add crop marks to each page with JS
            document.querySelectorAll('.page').forEach(page => {
                // Create 8 crop mark lines (2 per corner)
                const marks = [
                    // Top-left
                    {top:'3mm',left:'0',width:'2.5mm',height:'0',borderTop:'0.25pt solid #000'},
                    {top:'0',left:'3mm',width:'0',height:'2.5mm',borderLeft:'0.25pt solid #000'},
                    // Top-right
                    {top:'3mm',right:'0',width:'2.5mm',height:'0',borderTop:'0.25pt solid #000'},
                    {top:'0',right:'3mm',width:'0',height:'2.5mm',borderRight:'0.25pt solid #000'},
                    // Bottom-left
                    {bottom:'3mm',left:'0',width:'2.5mm',height:'0',borderBottom:'0.25pt solid #000'},
                    {bottom:'0',left:'3mm',width:'0',height:'2.5mm',borderLeft:'0.25pt solid #000'},
                    // Bottom-right
                    {bottom:'3mm',right:'0',width:'2.5mm',height:'0',borderBottom:'0.25pt solid #000'},
                    {bottom:'0',right:'3mm',width:'0',height:'2.5mm',borderRight:'0.25pt solid #000'},
                ];
                marks.forEach(m => {
                    const el = document.createElement('div');
                    el.style.position = 'absolute';
                    el.style.zIndex = '9999';
                    Object.entries(m).forEach(([k,v]) => el.style[k] = v);
                    page.appendChild(el);
                });
            });
        }""")

        await page2.evaluate("() => document.fonts.ready")
        await page2.wait_for_timeout(4000)

        await page2.pdf(
            path=pdf_bleed,
            width="216mm",
            height="303mm",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            tagged=True,
        )
        size2 = os.path.getsize(pdf_bleed) / (1024*1024)
        print(f"BLEED PDF: {pdf_bleed} ({size2:.1f} MB)")
        print(f"")
        print(f"Trim: 210 x 297 mm")
        print(f"Bleed: 216 x 303 mm (3mm per side)")
        print(f"Pages: 20")

        await browser.close()

asyncio.run(main())
