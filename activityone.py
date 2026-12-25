try:
    a=int(input("enter a number:"))
    b=int(input("enter a number:"))
    c=a/b
    print(c)
except ZeroDivisionError:
    print("zero division error, you cannot div by 0")
except ValueError:
    print("value error, Enter numbers")
except:
    print ("An exception occured")