from random import choice
from csv import DictReader
import requests
from bs4 import BeautifulSoup


def read_quotes():
    with open("quotes.csv") as file:
        csv_reader = DictReader(file)
        return list(csv_reader)


def start_game(quotes):
    base_url = "http://quotes.toscrape.com/"
    random_quote = choice(quotes)
    remaining_guesses = 4
    print("Here is a quote: ")
    print(random_quote)
    guess = ""
    while guess.lower() != random_quote["author"].lower() and remaining_guesses > 0:
        guess = input(f"Who said this quote? Guesses remaining: {remaining_guesses} \n")
        remaining_guesses -= 1
        #     第一次提醒作家的生日, 出生地
        if remaining_guesses == 3:
            author_description = requests.get(f"{base_url}{random_quote['link']}")
            soup = BeautifulSoup(author_description.text, "html.parser")
            born_date = soup.find(class_="author-born-date").get_text()
            born_place = soup.find(class_="author-born-location").get_text()
            print(f"Here is a hint: The author was born in {born_date}, place: {born_place}")
        #     第二次提醒作家名字的首字母
        elif remaining_guesses == 2:
            print(f"Here is a hint: The author's first name starts with {random_quote['author'][0]}")
        elif remaining_guesses == 1:
            print(f"Here is a hint: The author's last name starts with {random_quote['author'].split(' ')[1][0]}")
        else:
            print(f"Sorry you ran out of guesses, the answer was {random_quote['author']}")
    
    again = ''
    while again.lower() not in ("y", "yes", "no", "n"):
        again = input("Would you like to play again (y/n) ? \n")
    
    if again.lower() in ("y", "yes"):
        start_game(quotes)
    else:
        print("stop now !")


start_game(read_quotes())