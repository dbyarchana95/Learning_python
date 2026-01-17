list1 = ["India","USA","Australia","UK"]
list2 = ["Pune","New York","Sydney","London"]

s = zip(list1, list2)
print(list(s))

total_cost = [45,67,65,87]
sale_price = [55,77,89,76]

for x,y in zip(total_cost,sale_price):
    print(y-x)