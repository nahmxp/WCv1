import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def get_all_links(url):
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')
        links = set()
        for a in soup.find_all('a', href=True):
            link = urljoin(url, a['href'])
            if link.startswith('http'):
                links.add(link)
        return list(links)
    except Exception as e:
        print(f"Error fetching links from {url}: {e}")
        return []

def scrape_page(url):
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, 'html.parser')
        # Get all text content
        return soup.get_text(separator=' ', strip=True)
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""
