f1 = open("file_1","r+")
print(f1.tell())

f1.write("hello")
print(f1.tell())

print(f1.read())