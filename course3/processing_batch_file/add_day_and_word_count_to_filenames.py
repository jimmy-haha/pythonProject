import os
from datetime import datetime

filenames = os.listdir("files")

for filename in filenames:
    with open("files_for_line_chart/" + filename, "r") as file:
        text = file.read()
        words_count = len(text.split())
        filename_without_txt = filename[:-4]
        day = datetime.now().strftime("%A")
        new_filename = f'{filename_without_txt}-{words_count}-{day}.txt'
        
        os.rename("files_for_line_chart/" + filename, "files_for_line_chart/" + new_filename)
