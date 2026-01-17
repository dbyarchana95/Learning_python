f = open ("writedemo.txt","r")
#print(f.read())
print (f.readline())
print(f.readline())
f.close()

f = open("writedemo.txt","a")
f.write("\n" + "Some content, Some content, Some content, Some content")
f.close()