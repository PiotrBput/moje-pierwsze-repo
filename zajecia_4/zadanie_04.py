n = int(input())
lista = []
while n < 0:
    n = int(input())

for i in range(n):    
    lista.append(int(input()))
    

lista2 = []

for a in lista:
    if a >=0:
        lista2.append(a)

print("Dodatnie:", lista2)
print("Liczba dodatnich:", len(lista2))




