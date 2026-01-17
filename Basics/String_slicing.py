# s[i:j] - slice of s from i to j
# s[i:j:k] - slice of s from i to j with step k
# s[startindex:endindex:step]

s = "welcome to software testing mentor and rcv academy"
print(s[0])

print(s[-1])
print(s[0:8])
print(s[4:8:2])

print("reverse the string: ",s[::-1])
y = "name, age, city"
print(y.index(','))
print(y[0:y.index(',')])