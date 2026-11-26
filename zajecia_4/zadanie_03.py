n=int(input())
lista = []
suma = int()
for i in range(n):
    lista.append(int(input()))



for a in lista:
    suma = a + suma

print("Suma:", suma)
print("Średnia:", suma/n)
