# agent_tools.py

from langchain_core.tools import tool
from playwright_tool import PlaywrightTool
from langchain_google_genai import ChatGoogleGenerativeAI
from PIL import Image
import io
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------
# Gemini Vision Model
# ---------------------------------------------------

vision_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# ---------------------------------------------------
# GLOBAL BROWSER (lazy start)
# ---------------------------------------------------

browser = PlaywrightTool(headless=False)
browser_started = False


async def ensure_browser():
    global browser_started
    if not browser_started:
        await browser.start()
        browser_started = True


# ---------------------------------------------------
# NAVIGATION TOOLS
# ---------------------------------------------------

@tool
async def open_url(url: str) -> str:
    """Open a website URL."""
    await ensure_browser()
    return await browser.safe_action(browser.open, url)


@tool
async def new_tab(url: str) -> str:
    """Open a new browser tab."""
    await ensure_browser()
    return await browser.safe_action(browser.new_tab, url)


@tool
async def close_browser(_: str = "") -> str:
    """Close the browser session."""
    return await browser.close()


# ---------------------------------------------------
# INTERACTION TOOLS
# ---------------------------------------------------

@tool
async def click_element(selector: str) -> str:
    """Click an element using CSS selector."""
    return await browser.safe_action(browser.click, selector)


@tool
async def type_text(data: str) -> str:
    """
    Type text into an element.
    Format: selector|||text
    Example: input[name='q']|||iphone 15
    """
    try:
        selector, text = data.split("|||")
        return await browser.safe_action(
            browser.type,
            selector.strip(),
            text.strip()
        )
    except Exception as e:
        return f"Invalid format. Use selector|||text. Error: {str(e)}"


@tool
async def scroll_page(pixels: str) -> str:
    """Scroll page vertically by pixel amount."""
    try:
        return await browser.safe_action(browser.scroll, int(pixels))
    except:
        return "Invalid pixel value"


@tool
async def scroll_to_bottom(_: str = "") -> str:
    """Scroll to bottom of the page."""
    return await browser.safe_action(browser.scroll_to_bottom)


# ---------------------------------------------------
# EXTRACTION TOOLS
# ---------------------------------------------------

@tool
async def extract_text(selector: str) -> str:
    """Extract text from element using CSS selector."""
    return await browser.safe_action(browser.get_text, selector)


@tool
async def get_visible_text(_: str = "") -> str:
    """Extract all visible text from page body."""
    return await browser.safe_action(browser.get_visible_text)


@tool
async def get_clean_text(_: str = "") -> str:
    """Extract trimmed visible text (max 8000 chars)."""
    return await browser.safe_action(browser.get_clean_text)


@tool
async def get_html(_: str = "") -> str:
    """Get full HTML content of page."""
    return await browser.safe_action(browser.get_html)


# ---------------------------------------------------
# UTILITY TOOLS
# ---------------------------------------------------

@tool
async def run_javascript(script: str) -> str:
    """Execute custom JavaScript on the page."""
    return await browser.safe_action(browser.evaluate, script)


@tool
async def take_browser_screenshot(path: str = "screenshot.png") -> str:
    """Take browser screenshot and save to file."""
    return await browser.safe_action(browser.screenshot, path)


@tool
async def process_image(prompt: str, screenshot: bytes) -> str:
    """
    Analyze a webpage screenshot using Gemini Vision.
    """
    try:
        if not screenshot:
            return "Error: Screenshot data is empty."

        image = Image.open(io.BytesIO(screenshot))

        response = vision_llm.invoke([
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image", "image": image}
                ]
            }
        ])

        return response.content.strip()

    except Exception as e:
        return f"Vision processing error: {str(e)}"

from langchain.tools import BaseTool
import platform
from pathlib import Path
from datetime import datetime
from PIL import ImageGrab
import pyautogui
def take_system_screenshot() -> bytes:
    """
    Takes a system screenshot and returns it as raw PNG bytes.
    Works on Windows, Linux, and macOS.
    """
    system = platform.system()

    if system in ["Windows", "Linux"]:
        img = ImageGrab.grab()
    else:  # macOS
        img = pyautogui.screenshot()

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf.getvalue()
    


# ---------------------------------------------------
# EXPORT TOOL LIST
# ---------------------------------------------------

TOOLS = [
    open_url,
    new_tab,
    close_browser,
    click_element,
    type_text,
    scroll_page,
    scroll_to_bottom,
    extract_text,
    get_visible_text,
    get_clean_text,
    get_html,
    run_javascript,
    take_browser_screenshot,
    take_system_screenshot,
    process_image
]
























