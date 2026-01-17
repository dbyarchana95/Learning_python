# len(s): Return the number of items in an object, If object is string it will return the length
# str(): Coverts specified value into a string
# upper(): Coverts a string into upper case
# count(sub[, start[ , end]]) :Return the number of times a specified value is found in the string
# isupper(): Returns True if all characters in the string are upper case
# islower(): Returns True if all characters in the string are lower case
# split(sep=None, maxsplit=-1): Splits the string at the specified separator, and returns a
# rsplit : Splits a string into a list, starting from the right
#strip(): Returns a trimmed version of the string
# lstrip([chars]): Removes any leading charaters
#rstrip([chars]): Removes any trailing charaters
# replace(old,new[,count]): Replaces a specified phrase with another specified phrase.
# find(sub[, start[, end]]): Searches the string for a specified value and returns the position
# index(sub[, start[, end]]): Searched the string for specified value and returns the position

x = "rcv academy rcv academy rcv academy rcv academy rcv academy"
y = 756473687

print(len(x))
print(str(y))
z= str(y)
print(z.find("73"))
c= x.upper()
print(c)
print(x.count("rcv"))
print(x.count("rcv",10,30))
print(c.isupper())
x = "   ';';';77rcv academy rcv Academy rcv Academy rcv Academy 777    "
print(x.split())

print(x.strip(';7 \''))
print(x.lstrip(';7 \''))
print(x.replace("rcv","stm",2))
print(x.find("rcv"))
print(x.index("rcv"))