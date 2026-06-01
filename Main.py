try:
    n=int(input("enter a number:"))
    print("enter number is:",n)
except ValueError as ex:
    print ("execption",ex)