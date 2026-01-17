# used to iterate over the sequence lise list, string, dictionary, set or tuple
# Less like the for loop in the other programming language

cities = [["India","Delhi"],["Australia","Melbourne"],["Canada","Vancouver"],["USA","New York"]]
for country,city in cities:
    print("country is "+country+ " and city is " +city)

citiess = {"Delhi","New York"}
for city in citiess:
    print(city)

my_dictionary = dict(cities)
print(my_dictionary)
for country, city in my_dictionary.items():
    print(country,city)
    for s in country:
        print(s)