n = int(input())
lista = []
while n < 0:
    n = int(input())

for i in range(n): 
    a = int(input())   
    while a>100 or a<0:
        print("Niepoprawny wynik")
        a = int(input())
    lista.append(a)
b = int()


for liczba in lista:
    b = liczba + b


zal = []
for wynik in lista:
    if wynik >= 50:
        zal.append(wynik)



print("Wyniki:", lista)
print("Średnia", b/n)
print("Liczba zaliczeń", len(zal))