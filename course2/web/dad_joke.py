from random import choice
import requests
import pyfiglet
from termcolor import colored

figlet_format = pyfiglet.figlet_format('Dad Joke 3000')
colored_ascii = colored(figlet_format, color='magenta')

print(colored_ascii)

print('Let me tell you a joke! Give me a topic: ')
joke = input('-> ')

response = requests.get(
    'https://icanhazdadjoke.com/search',
    headers={
        'Accept': 'application/json'
    },
    params={
        'term': joke
    }
)

results = response.json()['results']
length = len(results)

if not length:
    print(f"Sorry, I don't have any joke about {joke}! Please try again.")
    
elif length > 1:
    print(f"I've got {length} jokes about {joke}. H ere's one:")
    print(choice(results).get('joke'))
else:
    print(f"I've got one joke about {joke}. Here it is:\n {results[0].get('joke')}")