from datetime import datetime

notes = []
while True:
    note = input("Enter your note for today, Type 'exit' to save and exit. \n")
    if note.lower() == 'exit':
        break
    notes.append(note)
    
dairy_name = datetime.now().strftime("%A") + "_dairy.txt"
with open(dairy_name, "w") as file:
    file.write("\n".join(notes))
    print(f"Your notes have been saved to {dairy_name}")

