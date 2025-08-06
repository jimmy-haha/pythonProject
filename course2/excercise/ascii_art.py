import pyfiglet
from termcolor import colored

colors = ('black', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white')

print('What would you like to print?')
msg = input('-> ')
print('What color')
color = input('-> ')

if color not in colors:
    color = 'magenta'
    ascii_art = pyfiglet.figlet_format(msg)
    colored_ascii = colored(ascii_art, color=color, on_color='on_green')
    print(colored_ascii)