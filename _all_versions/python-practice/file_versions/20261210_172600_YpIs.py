f1 = open("file_1","r")
print(f1.tell())

f1.write("hello")
print(f1.tell())
data = f1.read()
print(data)