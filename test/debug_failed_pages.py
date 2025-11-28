"""
调试失败的页面结构
"""
import asyncio
from playwright.async_api import async_playwright

async def test_failed_pages():
    failed_urls = [
        "https://developers.weixin.qq.com/doc/store/shop/",
        "https://developers.weixin.qq.com/doc/store/shop/dev_before/UnionID.html",
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=1000)
        page = await browser.new_page()

        for url in failed_urls:
            print(f"\n{'='*60}")
            print(f"Testing: {url}")
            print('='*60)

            try:
                await page.goto(url, wait_until='networkidle', timeout=30000)
                await page.wait_for_timeout(3000)

                # Check for .doc-content
                doc_content_count = await page.locator('.doc-content').count()
                print(f".doc-content count: {doc_content_count}")

                # Check for alternative selectors
                alternative_selectors = [
                    '.markdown-body',
                    '.content',
                    'main',
                    'article',
                    '.documentation',
                    '.weui-article'
                ]

                for selector in alternative_selectors:
                    count = await page.locator(selector).count()
                    if count > 0:
                        print(f"  Found alternative selector: {selector} (count: {count})")

                # Check if page is empty or has content
                body_text = await page.text_content('body')
                print(f"Body text length: {len(body_text) if body_text else 0}")

                # Check for specific error messages
                if "404" in body_text or "Page Not Found" in body_text:
                    print("⚠️  Page returns 404 or not found")

                if "Access Denied" in body_text:
                    print("⚠️  Access Denied")

                # Screenshot
                await page.screenshot(path=f"debug_{url.split('/')[-2]}.png")
                print(f"Screenshot saved: debug_{url.split('/')[-2]}.png")

            except Exception as e:
                print(f"❌ Error: {e}")

            await page.wait_for_timeout(2000)

        await browser.close()

if __name__ == '__main__':
    asyncio.run(test_failed_pages())
