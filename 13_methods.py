#strings are immutable, will create new method not execute on old string
a = "Harrysh     ! !!!!     "
print(a)
print(len(a))
print(a.upper())
print(a.lower())
print(a)

print(a.rstrip("sh!"))           #only cut from tail(end)
print(a.replace("Harry","john")) #all occurences
print(a.split(" "))
print(a.capitalize())             #first letter capital where needed
print(a.center(50))
print(a.count("harrysh"))
print(a.endswith("har"))            # tell true or false
print(a.endswith("to,0,4"))
print(a.endswith("to,4,13"))
print(a.find("!"))
print(a.index("!"))
print(a.isprintable())
print(a.isspace())
print(a.istitle())
print(a.swapcase())                  #swap letters from capital to lower and vice versa
print(a.title())                      #make all first letters capital
