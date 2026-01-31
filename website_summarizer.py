import requests
import sys
from bs4 import BeautifulSoup
from IPython.display import Markdown, display
import ollama

# A class to represent a Webpage

class Website:
    """
    A utility class to represent a Website that we have scraped
    """
    url: str
    title: str
    text: str

    def __init__(self, url):
        """
        Create this Website object from the given url using the BeautifulSoup library
        """
        self.url = url
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')
        self.title = soup.title.string if soup.title else "No title found"
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        self.text = soup.body.get_text(separator="\n", strip=True)

if len(sys.argv) > 1:
    url = sys.argv[1]
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
else:
    url = "https://anthropic.com"

web = Website(url)
print(web.title)
print(web.text)
