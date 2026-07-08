from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}

def fetch_web_contents(url):
    """
    Return the title and the content of a website at the given url;
    trunncate to 300 charecters as a sensible limit
    """
    respose = requests.get(url,headers=headers,timeout=60)
    soup = BeautifulSoup(respose.text,'html.parser')

    title = soup.title.string if soup.title else "No title found"
    if soup.body:
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text_content = soup.body.get_text(separator="\n", strip=True)

    else:
        text_content = "No content found"
    
    return (title + "\n\n" + text_content)[:30000]

    

def fetch_website_links(url):
    """
    Return the links on the webiste at the given url
    I realize this is inefficient as we're parsing twice! This is to keep the code in the lab simple.
    Feel free to use a class and optimize it!
    """
    response = requests.get(url, headers=headers, timeout=60)
    soup = BeautifulSoup(response.content, "html.parser")

    links = []

    for link in soup.find_all("a"):
        href = link.get("href")

        if not href:
            continue
        if href.startswith("#"):
            continue
        if "javascript:" in href:
            continue

        full_url = urljoin(url, href)
        links.append(full_url)

    return list(set(links)) 


    

    
    
    
