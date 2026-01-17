# Variable scope in Python - boundary of variables within a program
# Local Scope
# Global Scope
# global keyword
# LEGB rule: Local -> Enclosing -> Global -> Built-in

x=20
def var_scope_demo():
    global y
    y= 20
    print(y)
    print(x)

def var_scope_demo1():
    print(x)
    print(y)

var_scope_demo()
var_scope_demo1()

x = 100
def var_scope_demo():
    x=20
    print(x)
    def var_scope_demo1():
        x = 50
        print(x)
        def grand_child():
            x=40
            print(x)
        grand_child()
    var_scope_demo1()

var_scope_demo()
