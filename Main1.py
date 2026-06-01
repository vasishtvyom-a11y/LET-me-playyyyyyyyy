try:
    n1,n2=eval(input("enter two number seprated by comma:"))
    res=n1/n2
    print("result:",res)
except ZeroDivisionError:
    print("divison by zero error")
except SyntaxError:
    print("comma is missing")
except:
    print("wrong input")
else:
    print("No execptions")
finally:
    print("this wil execute no matter what")
    