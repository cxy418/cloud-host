def greet(name):
    return "Hello, %s! Welcome to cloud-host." % name

def sum_two(a, b):
    return a + b

def mul_two(a, b):
    return a * b

def sub_two(a, b):
    return a - b

#def div_two(a, b):
 #   return a / b


def main():
    name = "cxy"
    print(greet(name))
    print("1 + 2 = %d" % sum_two(1, 2))
    print("3 * 4 = %d" % mul_two(3, 4))
    print("10 - 4 = %d" % sub_two(10, 4))
#    print("10 / 2 = %d" % div_two(10, 2))

    print("This is the GitHub Python hosting lab.")

if __name__ == "__main__":
    main()

