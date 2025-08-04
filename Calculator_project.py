def calculatorDisplay():
    display='''Welcome to calculator
Choose one operation:
1.Add
2.Subtract
3.Multiplication
4.Division
5.Modulo
6.Exit
   '''
    return display
def calculatorFunction(user_choice):
    if user_choice==1:
      print("Lets perform addition")
      a,b=user_input()
      output=addition(a,b)
      return f"The sum is:{output}"
    elif user_choice==2:
      print("Lets perform subtraction")
      a,b=user_input()
      output=subtraction(a,b)
      return f"The difference is:{output}"
    elif user_choice==3:
      print("Lets perform multiplication")
      a,b=user_input()
      output=product(a,b)
      return f"The product is:{output}"
    elif user_choice==4:
      print("Lets perform division")
      a,b=user_input()
      output=quotient(a,b)
      return f"The quotient is:{output}"
    elif user_choice==5:
      print("Lets perform modulo")
      a,b=user_input()
      output=remainder(a,b)
      return f"The remainder is:{output}"
    else:
      return("Exiting the calculator,byebye!")
def user_input():
       print("Give two numbers on two lines")
       a = int(input("Number 1 is:"))
       b = int(input("Number 2 is:"))
       return a,b
def addition(a,b):
    return(a+b)
def subtraction(a,b):
    return(a-b)
def product(a,b):
    return (a*b)
def quotient(a,b):
    return(a//b)
def remainder(a,b):
    return(a%b)
if __name__ =="__main__":
    while True:
       print(calculatorDisplay())
       user_choice=int(input("Select the operation:"))
       value=calculatorFunction(user_choice)
       print(value)  
       if user_choice==6:
         break

    

       
    
          