import requests
from bs4 import BeautifulSoup
from csv import DictWriter


def get_quotes():
    base_url = "http://quotes.toscrape.com/"
    url = "page/1"
    all_quotes = []
    while url:
        response = requests.get(f"{base_url}{url}")
        print(f"Now scraping: {base_url}{url}")
        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all(class_="quote")
        
        for quote in quotes:
            all_quotes.append({
                "text": quote.find(class_="text").get_text(),
                "author": quote.find(class_="author").get_text(),
                "link": quote.find("a")["href"]
            })
        button = soup.find(class_="next")
        url = soup.find(class_="next").find("a")["href"] if button else None
    
    return all_quotes


def write_csv():
    with open("quotes.csv", "w") as file:
        headers = ["text", "author", "link"]
        csv_writer = DictWriter(file, fieldnames=headers)
        csv_writer.writeheader()
        
        quotes = get_quotes()
        for quote in quotes:
            csv_writer.writerow(quote)


write_csv()
