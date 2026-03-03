import asyncio
import random
from playwright.async_api import async_playwright


class PlaywrightTool:
    def __init__(self, headless=True, timeout=10000):
        self.headless = headless
        self.timeout = timeout
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    # -----------------------------
    # Start / Stop
    # -----------------------------

    async def start(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless
        )
        self.context = await self.browser.new_context()
        self.page = await self.context.new_page()
        self.page.set_default_timeout(self.timeout)
        return "Browser started"

    async def close(self):
        await self.browser.close()
        await self.playwright.stop()
        return "Browser closed"

    # -----------------------------
    # Utility
    # -----------------------------

    async def human_delay(self, min_sec=0.5, max_sec=1.5):
        await asyncio.sleep(random.uniform(min_sec, max_sec))

    async def evaluate(self, script: str):
        return await self.page.evaluate(script)

    async def get_html(self):
        return await self.page.content()

    async def screenshot(self, path="screenshot.png"):
        await self.page.screenshot(path=path)
        return f"Saved screenshot to {path}"

    async def screenshot_bytes(self):
        return await self.page.screenshot()
    async def get_visible_text(self):
        return await self.page.inner_text("body")
    async def get_clean_text(self):
        content=await self.page.inner_text("body")
        return content[:8000]
    

    # -----------------------------
    # Navigation
    # -----------------------------

    async def open(self, url: str, wait_until="networkidle"):
        await self.page.goto(url, wait_until=wait_until)
        return f"Opened {url}"

    async def new_tab(self, url: str):
        page = await self.context.new_page()
        await page.goto(url)
        self.page = page
        return f"Opened new tab {url}"

    # -----------------------------
    # Interaction
    # -----------------------------

    async def click(self, selector: str):
        await self.page.wait_for_selector(selector)
        await self.human_delay()
        await self.page.click(selector)
        return f"Clicked {selector}"

    async def type(self, selector: str, text: str):
        await self.page.wait_for_selector(selector)
        await self.human_delay()
        await self.page.fill(selector, text)
        return f"Typed into {selector}"

    async def get_text(self, selector: str):
        await self.page.wait_for_selector(selector)
        text = await self.page.text_content(selector)
        return text

    async def scroll(self, pixels=1000):
        await self.page.evaluate(f"window.scrollBy(0, {pixels})")
        return f"Scrolled {pixels}px"

    async def scroll_to_bottom(self):
        await self.page.evaluate(
            "window.scrollTo(0, document.body.scrollHeight)"
        )
        return "Scrolled to bottom"

    # -----------------------------
    # Safe Wrapper (for AI agents)
    # -----------------------------

    async def safe_action(self, action, *args):
        try:
            return await action(*args)
        except Exception as e:
            return f"Error: {str(e)}"

    async def retry_action(self, action, *args, retries=3):
        for attempt in range(retries):
            try:
                return await action(*args)
            except Exception:
                await asyncio.sleep(1)
        return f"Failed after {retries} retries"
    






































































































    