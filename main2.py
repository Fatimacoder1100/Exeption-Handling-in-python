try:
    num1 = int(input(" Enter a number : "))
    num2 = int(input(" Enter a number : "))
    result = num1/num2
    print("There's your result",result)

except ZeroDivisionError:
    print("Zero is not a divisible number.")
except ValueError:
    print("Enter a numerical number.")
except NameError as ex:
    print("Enter an existing name." , ex)
except:
    print("An error occured.")
finally:
    print("No matter what will happen.")