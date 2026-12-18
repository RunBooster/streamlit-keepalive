import asyncio
from playwright.async_api import async_playwright

URLS = [
    "https://runbooster.streamlit.app",
    "https://planificateur-baouw.streamlit.app",
    "https://comparateur-runbooster.streamlit.app",
    "https://marathonmontblanc.streamlit.app",
    "https://convertisseur-vitesse-de-course.streamlit.app",
    "https://depense-energetique-course.streamlit.app",
    "https://trail-pacer.streamlit.app",
    "https://predicteur-runbooster.streamlit.app",
    "https://zone-entrainement.streamlit.app"]

async def visit_app(browser, url):
    print(f"\nVisite de : {url}")

    page = await browser.new_page()

    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=120000)
        await page.wait_for_timeout(5000)

        # Détection d'une app endormie
        wake_button = page.get_by_role(
            "button",
            name="Yes, get this app back up!"
        )

        if await wake_button.is_visible():
            print("Application endormie : réveil en cours...")
            await wake_button.click()
            await page.wait_for_timeout(10000)

        # Attente du chargement réel de Streamlit
        await page.wait_for_selector(
            '[data-testid="stAppViewContainer"]',
            timeout=180000
        )

        print(f"Application opérationnelle : {url}")

    except Exception as e:
        print(f"ÉCHEC sur {url} : {e}")

    finally:
        await page.close()


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        for url in URLS:
            await visit_app(browser, url)

        await browser.close()


asyncio.run(main())
