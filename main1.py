try:
    a = int ( input ( " Please enter number 1 " ) )
    b = int ( input ( " Please enter number 2 " ) )
    quotient = a / b
    print (f" the quotient of a and b is {quotient} " )
except ZeroDivisionError as e :
    print ( " Please do not divide the number by zero " )
except SyntaxError as e :
    print ( " Please check the syntax in the code " )
except IndentationError as e :
    print ( " Please check the identation error " )
except ValueError as e :
    print( " Please enter the integers number only " )
except:
    print ( " Please check your code " )
finally:
    print( " this block will always be executed " )