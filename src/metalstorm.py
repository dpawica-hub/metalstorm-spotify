from bs4 import BeautifulSoup
from rich import print
from playwright.sync_api import sync_playwright

class MetalStormClient:
    def __init__(self) -> None:
        self.base_url = "https://metalstorm.net/bands/albums_top.php"

    def fetch_top_albums(self, album_style: str = None, time_val: str = None) -> None:
        params = []
        if album_style: params.append(f"album_style={album_style}")

        # Logika wyboru: rok czy dekada?
        if time_val:
            if len(time_val) == 4:
                params.append(f"album_year={time_val}")
            else:
                params.append(f"album_decade={time_val}")

        url = self.base_url + ("?" + "&".join(params) if params else "")
        print(f"[yellow]Pobieram z adresu:[/yellow] [blue]{url}[/blue]")

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            page.goto(url)
            page.wait_for_timeout(3000)

            soup = BeautifulSoup(page.content(), "html.parser")
            rows = soup.find_all("tr")

            count = 0
            for row in rows:
                cells = row.find_all("td")
                if len(cells) >= 3:
                    band_link = row.find("a", href=lambda h: h and "band_id=" in h)
                    album_link = row.find("a", href=lambda h: h and "album_id=" in h)

                    if band_link and album_link:
                        position_text = cells[0].get_text(strip=True)
                        if position_text and position_text[0].isdigit():
                            count += 1
                            print(f"{position_text} [bold white]{band_link.get_text(strip=True)}[/bold white] - [green]{album_link.get_text(strip=True)}[/green]")
                        if count >= 10: break

            if count == 0:
                print("[bold red]❌ Brak wyników![/bold red] Sprawdź czy wybrany styl lub okres nie jest zbyt wąski.")
            else:
                print(f"[bold green]✅ Pomyślnie pobrano {count} albumów.[/bold green]")

            browser.close()
