# max() Returns the largest item in an iterable
# min() Returns the smallest item in an iterable
# iter() Returns an iterator object
# reversed() Returns a reversed iterator
# next() Returns the next item in an iterable
# slice() Returns a slice object
# sorted() returns a sorted list
# sum() sums the items of an iterator
# input() ALlows user to input value

demo_tuple = (5,7,8,4,5,6,1)
print(sorted(demo_tuple))
print(sum(demo_tuple))
x = min(demo_tuple)
y = max(demo_tuple)
print(x,y)
i = iter(demo_tuple)
j = reversed(demo_tuple)
print(next(i))
print(next(j))

x= slice(2,5)
print(demo_tuple[x])
x = slice(2,5,2)
print(demo_tuple[x])

x=input("Enter your name: ")
print("Welcome "+x)