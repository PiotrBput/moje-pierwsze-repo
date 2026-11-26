n = int(input())
lista = []
while n < 0:
    n = int(input())

for i in range(n):
    lista.append(int(input()))
    i = i + 1

print(lista)