def greater_than(x,y):
    if x > y:
        return True
    else:
        return False

a = 10
b = 6
greaterThan = greater_than(a,b)
if greaterThan == True:
    print("The statement " + str(a) + " is greater than " + str(b) + " is true.")
else:
    print("The statement " + str(a) + " is greater than " + str(b) + " is false.")
