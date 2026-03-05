# a = int(input("enter a number: "))
# print(f"multiplication table of {a} is: ")

# try:
#     for i in range(1,11):
#      print(f"{a} x {i} = {a*i}")
# except:
#     print("invalid input")
    
# print("some impt lines of code")
# print("end of program")

try:
    num = int(input("enter an integer: "))
    a = [6,3]
    print(a[num])
except ValueError:
    print("number entered is not an integer: ")
except IndexError:
    print("index error")