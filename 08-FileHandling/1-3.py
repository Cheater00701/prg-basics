with open('email.txt', 'r') as file:
    content = file.read()
# The file is automatically closed when the block is exited 
print(content)