wert: int = int(input("Wie viele Werte sollen ausgegeben werden: "))
a, b = 0, 1

while wert != 0:
    print(b)
    a, b = b, a+b
    wert -= 1
