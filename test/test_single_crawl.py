"""
测试单个页面抓取
"""
import asyncio
from playwright.async_api import async_playwright
from src.config import SELECTORS

async def test_single_crawl():
    test_url = "https://developers.weixin.qq.com/doc/store/shop/"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        try:
            print(f"正在测试: {test_url}")
            await page.goto(test_url, timeout=30000)

            # 等待内容加载
            await page.wait_for_selector(SELECTORS["doc_content"], timeout=10000)

            # 获取HTML
            html = await page.content()
            content = await page.locator(SELECTORS["doc_content"]).text_content()

            print(f"✅ 成功！内容长度: {len(content)} 字符")
            print(f"前100字符: {content[:100]}")

            return True

        except Exception as e:
            print(f"❌ 失败: {e}")
            return False
        finally:
            await browser.close()

if __name__ == '__main__':
    result = asyncio.run(test_single_crawl())
    print("\n" + "="*60)
    if result:
        print("✅ 选择器修复成功！可以重新运行爬虫")
    else:
        print("❌ 选择器仍有问题，需要进一步调试")
    print("="*60)
