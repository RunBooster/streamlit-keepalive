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
    print(f"\nVisite : {url}", flush=True)

    page = await browser.new_page()

    try:
        # Ouverture rapide de la page
        await page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000
        )

        # Vérification du bouton de réveil
        wake_button = page.get_by_role(
            "button",
            name="Yes, get this app back up!"
        )

        if await wake_button.is_visible(timeout=3000):
            print("Réveil de l'application...", flush=True)
            await wake_button.click()

        # Vérification du chargement Streamlit
        await page.wait_for_selector(
            '[data-testid="stAppViewContainer"]',
            timeout=45000
        )

        print(f"OK : {url}", flush=True)
        return True

    except Exception as e:
        print(f"ERREUR : {url} - {e}", flush=True)
        return False

    finally:
        await page.close()


async def main():
    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch()

        for url in URLS:
            result = await visit_app(browser, url)
            results.append(result)

        await browser.close()

    print("\n========== BILAN ==========", flush=True)
    print(f"Applications opérationnelles : {sum(results)}/{len(results)}", flush=True)
    print("===========================", flush=True)


asyncio.run(main())

