from bs4 import BeautifulSoup
import requests 

def scrape_website(url):
    try:
        headers ={
            "User-Agent": "Mozilla/5.0"
        }
        
        response = requests.get(
            url,
            headers= headers,
            timeout= 15
        )
        
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav","footer", "header"]):
            tag.decompose()
            
        #Extarct page title 
        title = soup.title.get_text(strip=True) if soup.title else "No Title"

        headings =[
            heading.get_text(strip=True)
            for heading in soup.find_all(["h1", "h2", "h3"])
        ]
        
        # Extract paragraphs
        paragraphs= [
            p.get_text(" ", strip = True)
            for p in soup.find_all("p")
            if p.get_text(strip=True)
        ]
        
        return {
            "url": url,
            "title": title,
            "headings": headings,
            "content": paragraphs
        }
    except requests.RequestException as e: 
        return {"error":str(e)}
if __name__ == "__main__":
    result = scrape_website("https://www.google.com/")
    print(result)