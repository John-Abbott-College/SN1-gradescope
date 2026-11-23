def try_me():
    pair = get_parity
    print(pair)

def get_parity(num):
    if num % 2 == 0:
        return True
    else:
        return False
    
def does_return(thing):
    for i in range(10):
        if thing % 3 == 0:
            return 2
    return

def my_function():
    print("hello world!")

    for p in range(10):
        print(f"dude {p}")

    my_tup = (10, 7)

    dict = {"foo": "bar"}


    def MyFunction(a: int):
        print("yuck")    


def func_with_params(a, c, b):
    pass


def called():
    pass

def caller2():
    called()
    called()

def caller1():
    called()

def callerN():
    for i in [1, 2]:
        print("hi")