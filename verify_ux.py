from playwright.sync_api import sync_playwright

def run_cuj(page):
    # Wait for the server to be ready
    import time
    for _ in range(10):
        try:
            page.goto("http://localhost:1420")
            break
        except:
            time.sleep(1)

    page.wait_for_timeout(1000)

    # Click the DJ/Music element to open the DJ dock
    # Find the DJ by role or text. Since it's a 3D canvas we'll just click the canvas roughly where it might be,
    # or look for a DOM element if it exists. Looking at the code, it uses a raycaster for clicks.
    # We can also just run JS to open the dock since it's hard to click 3D objects with Playwright.
    page.evaluate("window.__debug_open_dj_dock && window.__debug_open_dj_dock()")

    # Wait for dock to open
    page.wait_for_timeout(500)

    # Alternatively we can try to find the DJ dock close button directly if it's already in the DOM but hidden
    # Let's find the controls we modified
    controls = page.locator(".dj-dock-controls")
    close_btn = page.locator(".dj-dock-close")

    # Take screenshot of the dock or the page
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    import os
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
