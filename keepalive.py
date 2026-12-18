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
        response = await page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        status = response.status if response else "Inconnu"

        print(f"Réponse HTTP : {status}", flush=True)

        # Détection d'une éventuelle page de réveil
        wake_button = page.get_by_role(
            "button",
            name="Yes, get this app back up!"
        )

        if await wake_button.count() > 0 and await wake_button.is_visible():
            print("Réveil de l'application...", flush=True)
            await wake_button.click()
            await page.wait_for_timeout(15000)

        else:
            # Laisser le temps au navigateur de charger l'application
            await page.wait_for_timeout(10000)

        print(f"Titre de la page : {await page.title()}", flush=True)
        print(f"Visite terminée : {url}", flush=True)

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
    print(f"Visites réussies : {sum(results)}/{len(results)}", flush=True)
    print("===========================", flush=True)


asyncio.run(main())


