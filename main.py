from playwright.sync_api import sync_playwright
import random, time

USERNAME = "your_qa_username"
PASSWORD = "your_qa_password"

COMMENTS = ["interesting!", "nice share", "thanks for this", "cool", "good point"]

def login(page):
    page.goto("https://www.reddit.com/login/")
    page.fill('input[name="username"]', USERNAME)
    page.fill('input[name="password"]', PASSWORD)
    page.click('button[type="submit"]')
    time.sleep(2)

def browse_and_comment(page):
    page.goto("https://www.reddit.com/")
    time.sleep(2)
    posts = page.query_selector_all('a[data-click-id="body"]')
    if not posts:
        return
    random.choice(posts).click()
    time.sleep(2)
    try:
        page.click('[placeholder="Add a comment"]', timeout=3000)
        page.keyboard.type(random.choice(COMMENTS))
        page.click('button:has-text("Comment")')
        time.sleep(1)
    except:
        pass

def maybe_post(page):
    if random.random() > 0.3:
        return
    page.goto("https://www.reddit.com/r/test/submit")
    time.sleep(1)
    page.fill('[placeholder*="Title"]', f"QA test post {random.randint(1000,9999)}")
    page.fill('[data-lexical-editor]', "QA test post body.")
    page.click('button:has-text("Post")')
    time.sleep(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    login(page)
    browse_and_comment(page)
    maybe_post(page)
    browser.close()
