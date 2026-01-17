# Positional Arguments
# Keyword Arguments
# Required Arguments
# Optional Arguments
def sub_demo(x,y):
    return x-y

z = sub_demo(4,8)
print(z)

def sub_demo(x=5,y=4):
    return x-y

print(sub_demo(8,6))
print(sub_demo(6))
print(sub_demo)
print(sub_demo(y=10))

