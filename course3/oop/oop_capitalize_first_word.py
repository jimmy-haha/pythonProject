class File:
    def __init__(self, file_path):
        self.file_path = file_path
    
    def read(self):
        with open(self.file_path) as f:
            return f.read()
    
    def write(self, content):
        with open("capitalize.txt", "w") as f:
            f.write(content)


class Text:
    def __init__(self, content):
        self.content = content
    
    def capitalize(self):
        return ". ".join([sentence.capitalize() for sentence in self.content.split(". ")])


file = File("snowwhite.txt")
content = file.read()
text = Text(content).capitalize()
file.write(text)
