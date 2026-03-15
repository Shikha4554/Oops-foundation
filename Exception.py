# #Specific Exception Handeling
# try:
#     a=int(input("Enter the number"))
#     b=int(input("Enter the number"))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't divide by zero") #Case 1st
# except ValueError:
#     print("Invalid operand") #Case 2nd
# else:
#     print("No errors")

# finally:
#     print("Execution is completed")

# try:
#     d1={'a':10,'b':20,'c':4}
#     print(d1['h'])
# except KeyError:
#     print("key not found")
# else:
#     print("No errors are there")
# finally:
#     print("Execution completed")

# #Generic exception handeling
# try:
#     a=int(input("Enter the number"))
#     b=int(input("Enter the number"))
#     print(a/b)
# except Exception:
#     print("Error accoured")

# else:
#     print("No error")
# finally:
#     print("Execution completed")

# # try:
# #     i=0
# #     while True:
# #         print(i)
# #         i+=1
# # except Exception:
# #     print("An error accoured")


# #Default exception handeling

# try:
#     i=0
#     while True:
#         print(i)
#         i+=1
# except:
#     print("An error accoured")

#User defined Exception
class InvalidValue(Exception):
    def __init__(self,age,message="Age must be greater then 18"):
        self.age=age
        self.message=message
        super().__init__(message)
def validateAge():
    age=int(input("Enter your age"))

    if age<18:
        raise InvalidValue("Age must be greater then 18")
    else:
        print("Procee...")
try:
    validateAge()
except InvalidValue as e:
    print(e.message)

#Asertion error
age=int(input("Enter your age"))
assert age<18, "Age must be grater then 18"
print("Proceed")