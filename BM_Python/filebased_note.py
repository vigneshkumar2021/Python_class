note = input("Write a note: ")

with open("notes.txt", "a") as f:
    f.write(note + "\n")

print("Note saved!")
