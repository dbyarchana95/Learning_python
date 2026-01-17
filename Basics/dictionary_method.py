# get() Returns the value for specified key in the dictionary
# keys() Returns a cpy of dictionary's keys
# items() Returns a copy for dictionarie's key value pair
# values() Returns a copy of the values in the dictionary
# pop() Removes the item with the specified key
# popitem() Removes the arbitrary key:value pair
# update() Adds the specified key-value pairs to dictionary
# copy() returns a copy of the dictionary
# clear() removes all the elements from the dictionary

demo_dict2 = {"qa":"testurl","uat":"uaturl","preprod":"preproduurl"}
print(demo_dict2.get("preprod"))
print(demo_dict2.values())
print(demo_dict2.pop("uat"))
print(demo_dict2.popitem())

demo_dict2.update({"prod":"produrl"})
demo_copy = demo_dict2.copy()
print(demo_dict2)
print(demo_copy)
demo_copy.clear()
print(demo_copy)