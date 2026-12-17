f1 = open("file_1","w+")
print(f1.tell())

f1.write("hello")
print(f1.tell())
f1.seek(0)
print(f1.tell())
data = f1.read()
print(data)