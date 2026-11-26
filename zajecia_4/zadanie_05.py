n = int(input())
lista = []
while n < 0:
    n = int(input())

for i in range(n):    
    lista.append(int(input()))
najwieksza = lista[0]
for a in lista:

    if a > najwieksza:
        najwieksza = a

print("Największa:", najwieksza)
    