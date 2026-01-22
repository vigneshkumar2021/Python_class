# Write file
file = open("data.txt", "w")
file.write("Hello Python")
file.close()

# Read file
file = open("data.txt", "r")
print(file.read())
file.close()
