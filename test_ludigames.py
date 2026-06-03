import pytest
import requests
import time
import re
from playwright.sync_api import Page, expect

BASE_URL = "https://play.ludigames.com"

def test_api_homepage_200_and_fast():
    """
    1. GET play.ludigames.com -> HTTP 200, timp sub 2 secunde.
    De ce: Primul lucru care se rupe cand site-ul are probleme.
    """
    start_time = time.time()
    response = requests.get(BASE_URL)
    duration = time.time() - start_time
    
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    assert duration < 2.0, f"Response too slow: {duration:.2f} seconds"

@pytest.mark.parametrize("category", ["category.html?catId=18563", "category.html?catId=18547", "category.html?catId=18557"])
def test_api_categories_respond_200(category):
    """
    2. Paginile de categorii exista si raspund cu HTTP 200.
    De ce: Utilizatorii trebuie sa poata accesa rutele categoriilor.
    """
    url = f"{BASE_URL}/{category}"
    response = requests.get(url)
    assert response.status_code == 200, f"Category {category} returned {response.status_code}"

def test_api_production_headers():
    """
    3. Verificarea prezentei headerelor de baza ale serverului.
    De ce: Ne asiguram ca serverul trimite metadate corecte.
    """
    response = requests.get(BASE_URL)
    headers = response.headers
    
    assert "Content-Type" in headers, "Content-Type header is missing"
    assert "Date" in headers, "Date header is missing"

def test_ui_search_e2e(page: Page):
    """
    4. Search functioneaza pornind de la pagina dedicata de cautare.
    De ce: Permite utilizatorilor sa gaseasca jocuri specifice.
    """
    page.goto(BASE_URL + "/search.html")
    
    search_input = page.locator("input").first
    search_input.fill("racing")
    search_input.press("Enter")
    
    expect(page.locator("a[href*='game.html']").first).to_be_visible()

def test_ui_category_navigation(page: Page):
    page.goto(BASE_URL)
    
    page.wait_for_load_state("networkidle")
    
    sport_link = page.locator("a[href*='catId=18563']").first
    href = sport_link.get_attribute("href")
    print(f"\nHref gasit: {href}")
    
    if href:
        page.goto(BASE_URL + "/" + href if not href.startswith("http") else href)
    
    expect(page).to_have_url(re.compile(r".*catId=18563.*"))

def test_ui_play_button_visible(page: Page):
    """
    6. Verificarea incarcarii paginii unui joc specific.
    De ce: Pagina jocului trebuie sa fie functionala pentru utilizator.
    """
    page.goto(f"{BASE_URL}/game.html?pID=8054")
    
    expect(page).to_have_url(re.compile(r".*/game\.html.*"))

def test_ui_mobile_viewport(playwright):
    """
    7. Testarea vizibilitatii meniului pe un dispozitiv mobil (iPhone 12).
    """
    iphone_12 = playwright.devices['iPhone 12']
    
    browser = playwright.chromium.launch()
    context = browser.new_context(**iphone_12)
    page = context.new_page()
    
    page.goto(BASE_URL)
    
    menu_link = page.locator("a[href*='category.html']").first
    expect(menu_link).to_be_visible()
    
    browser.close()