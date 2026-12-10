while True:
    try:
        n1 = int(input("Enter n1: "))
        n2 = int(input("Enter n2: "))
        print(n1/n2)
        break

    except ValueError:
               print("Enter integer values only!!")
    except ZeroDivisionError:
               print("Number cannot be divided by Zero!!")
    
    else:
        print("This is else block")

    finally:
        print("This is finally block")
    