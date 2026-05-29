def ans(a, b):
    try:
        x=a/b
    except ZeroDivisionError:
        print("not possible to divided by Zero")
    except TypeError:
        print("Enter valid Type")
    else:
        print(x)
ans(3, "z")
