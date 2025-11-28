"""
快速诊断页面结构问题
"""
import asyncio
from playwright.async_api import async_playwright
from src.config import SELECTORS

async def diagnose():
    # 测试一个简单的API文档页面
    test_url = "https://developers.weixin.qq.com/doc/store/shop/api/"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=1000)
        page = await browser.new_page()

        try:
            print(f"访问: {test_url}")
            await page.goto(test_url, timeout=30000, wait_until='networkidle')
            await page.wait_for_timeout(3000)

            # 检查原始HTML
            html = await page.content()
            print(f"HTML长度: {len(html)}")

            # 检查是否有doc-content
            doc_content = await page.locator('.doc-content').count()
            print(f".doc-content 元素数量: {doc_content}")

            # 检查body内容
            body_text = await page.text_content('body')
            print(f"Body文本长度: {len(body_text) if body_text else 0}")

            # 检查是否有错误页面
            if "404" in body_text or "Not Found" in body_text:
                print("❌ 页面返回404")
            if "Access Denied" in body_text or "Forbidden" in body_text:
                print("❌ 页面被拒绝访问")
            if "验证" in body_text or "captcha" in body_text.lower():
                print("⚠️ 页面可能需要验证")

            # 检查页面标题
            title = await page.title()
            print(f"页面标题: {title}")

            # 检查所有可能的内容容器
            selectors = [
                '.doc-content',
                '.markdown-body',
                '.content',
                'main',
                'article',
                '.documentation',
                '#app',
                '.main',
                '.container'
            ]

            print("\n所有可能的选择器:")
            for sel in selectors:
                count = await page.locator(sel).count()
                if count > 0:
                    text_len = len(await page.text_content(sel) or "")
                    print(f"  ✅ {sel}: {count}个元素, 内容长度: {text_len}")

        except Exception as e:
            print(f"❌ 错误: {e}")
        finally:
            await browser.close()

if __name__ == '__main__':
    asyncio.run(diagnose())
