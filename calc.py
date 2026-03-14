#calculadora
a = int(input("1st Num= "))
b = int(input("2nd Num= "))

o = int(input("1. Suma \n2.resta \n3.multi \n4.div \n"))

if o == 1:
    print(a+b)
elif o == 2:
    print(a-b)
elif o == 3:
    print(a*b)
elif o == 4:
    if b == 0:
        print("No se puede dividir entre 0")
    else:
        print(a/b)
else:
    print("Opcion invalidad")

