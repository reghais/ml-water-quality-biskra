import sys
from playwright.sync_api import sync_playwright

def run_cuj(page):
    # Navigate to home page
    print("Navigating to home page...")
    page.goto("http://127.0.0.1:4000/ml-water-quality-biskra/")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/home_eng.png")

    # Navigate to Arabic version
    print("Navigating to Arabic Home...")
    page.click("text=النسخة العربية")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/home_ar.png")

    # Navigate to Arabic Chapter 1
    print("Navigating to Arabic Chapter 1...")
    page.click("text=فصول الكتاب")
    page.wait_for_timeout(1000)
    page.click("text=الفصل 1: المقدمة")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/chapter1_ar.png")

    # Navigate to Arabic datasets
    print("Navigating to Arabic Datasets & Code...")
    page.click("text=البيانات والأكواد")
    page.wait_for_timeout(1000)
    page.screenshot(path="verification/screenshots/datasets_ar.png")

    print("Finished CUJ journey.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
