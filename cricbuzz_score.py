from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

URL = "https://www.cricbuzz.com/"

MATCH_CARD_SELECTOR = (
    'a[href*="/live-cricket-stream/"][href*="aus-vs-nz-1st-test"]'
)
TEAM_ROWS_SELECTOR = (
    "div.flex.flex-col.gap-3.mb-2.pt-4 "
    "> div.flex.items-center.gap-4.justify-between"
)
HEADLESS = False


def fetch_live_score() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        page = browser.new_page(viewport={"width": 1280, "height": 800})

        try:
            page.goto(URL, wait_until="domcontentloaded")

            match_card = page.locator(MATCH_CARD_SELECTOR).first
            match_card.wait_for(state="visible", timeout=10000)

            team_rows = match_card.locator(TEAM_ROWS_SELECTOR)
            team_score = " ".join(team_rows.nth(0).inner_text().split())
            opponent = " ".join(team_rows.nth(1).inner_text().split())
            team = team_score.split(maxsplit=1)[0]
            print(f"{team} vs {opponent}")
            print(team_score)

        except PlaywrightTimeoutError:
            page_text = page.locator("body").inner_text().lower()
            if "access denied" in page_text:
                print("Cricbuzz denied this headless browser request. Set HEADLESS = False.")
            else:
                print("No live match score appeared on Cricbuzz within 10 seconds.")

        finally:
            page.screenshot(path="score.png")
            print("saved score.png")
            browser.close()


if __name__ == "__main__":
    fetch_live_score()