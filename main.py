import requests
from bs4 import BeautifulSoup
from typing import List

class QuoteScraper:
    """
    A simple quote scraper that extracts quotes from a given website.

    Attributes:
        url (str): The URL of the webpage to scrape.
    """

    def __init__(self, url: str):
        self.url = url

    def _get_page(self) -> requests.Response:
        """
        Sends a GET request to the specified URL and returns the response.

        Returns:
            requests.Response: The HTTP response from the server.
        """
        try:
            return requests.get(self.url)
        except requests.RequestException as e:
            print(f"Request error: {e}")
            raise

    def _parse_html(self, response: requests.Response) -> str:
        """
        Parses the HTML content of the webpage and extracts the quotes.

        Args:
            response (requests.Response): The HTTP response from the server.

        Returns:
            str: The parsed HTML content.
        """
        try:
            soup = BeautifulSoup(response.text, 'html.parser')
            return soup.get_text()
        except Exception as e:
            print(f"HTML parsing error: {e}")
            raise

    def scrape_quotes(self) -> List[str]:
        """
        Extracts quotes from the webpage and returns them as a list.

        Returns:
            List[str]: A list of extracted quotes.
        """
        response = self._get_page()
        if response.status_code != 200:
            print(f"Failed to retrieve page. Status code: {response.status_code}")
            return []

        html_content = self._parse_html(response)
        # Simple quote extraction logic (may need to be adjusted based on website structure)
        quotes = [line.strip() for line in html_content.split('\n') if line.strip()]
        return quotes


if __name__ == "__main__":
    url = "https://example.com/quotes"
    scraper = QuoteScraper(url)
    quotes = scraper.scrape_quotes()
    print("Extracted Quotes:")
    for quote in quotes:
        print(quote)