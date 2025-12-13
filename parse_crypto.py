import requests
from bs4 import BeautifulSoup

URL = "https://etherscan.io/tokens"
headers = {
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/127.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "en-US,en;q=0.9",
}

limit=int(input())
response = requests.get(URL, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")



name = soup.find_all("div", class_ = "hash-tag text-truncate fw-medium")
d=[]
for i in range(limit):
  l=[]
  l=name[i].text
  d.append(l)

d=d[:limit]


divs = soup.select('div.d-inline[data-bs-title]')
prices = [div.get_text(strip=True) for div in divs]
prices=prices[::2]

clean_prices=[]
for i in prices:
  number = i.replace("$", "").replace(",", "")
  clean_prices.append(float(number))
clean_prices=clean_prices[:limit]





links = []

for a in soup.find_all("a"):
    href = a.get("href")
    if href and href.startswith("/token/"):
        clean_href = href.split("#")[0]
        if clean_href not in links: 
            links.append(clean_href)
links=links[:limit]


final = list(zip(d, clean_prices, links))
final.sort(key=lambda x: x[1], reverse=True)


for i in range(limit):
   print(final[i])



