x = int(input("enter the value of x:"))

match x:
    case _ if x < 18:
        print("you cannot dreive")
    case _ if x >= 18:
        print("you can drive")

