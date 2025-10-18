"""
Serviciu pentru scraping prețuri analize
Caută pe web cele mai ieftine opțiuni
"""

class PriceScraperService:
    def __init__(self):
        pass
    
    def scrape_prices(self, analysis_type: str) -> list:
        """Caută prețuri pentru un tip de analiză"""
        # TODO: Implementează cu BeautifulSoup sau Selenium
        return [
            {"provider": "Laborator 1", "price": 100},
            {"provider": "Laborator 2", "price": 150}
        ]
