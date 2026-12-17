
import requests
from bs4 import BeautifulSoup


def scrape_website(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unnecessary elements
        for tag in soup([
            "script", "style", "nav",
            "footer", "header", "noscript",
            "iframe", "svg"
        ]):
            tag.decompose()

        # Extract title
        title = (
            soup.title.get_text(strip=True)
            if soup.title else "No Title"
        )

        # Extract headings
        headings = [
            h.get_text(" ", strip=True)
            for h in soup.find_all(["h1", "h2", "h3"])
            if h.get_text(strip=True)
        ]

        # Extract paragraph and div content
        content = []

        for tag in soup.find_all(["p", "div", "li"]):
            text = tag.get_text(" ", strip=True)

            if (
                len(text) > 40
                and text not in content
            ):
                content.append(text)

        # Limit extracted content
        content = content[:100]

        return {
            "url": url,
            "title": title,
            "headings": headings,
            "content": content
        }

    except requests.RequestException as e:
        return {
            "url": url,
            "error": str(e)
        }


if __name__ == "__main__":
    result = scrape_website(
        "https://www.iitb.ac.in/"
    )

    print(result)
