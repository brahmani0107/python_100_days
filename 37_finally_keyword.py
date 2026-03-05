def func1():
    try:
        l = [1,5,6,7]
        i = int(input("enter index: "))
        print([i])
        return 1
    except:
        print("some error occured")
        return 0
    finally:
        print("i am always excuted")
        
x = func1()
print(x)

