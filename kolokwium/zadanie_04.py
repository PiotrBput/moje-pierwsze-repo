n = int(input("Podaj ile liczb: "))
lista = []

for i in range(n):
    liczba = int(input())
    lista.append(liczba)

najwieksza = lista[0]
indeks = 0
for i in range(n):
    if lista[i] >= lista[0]:
        najwieksza = lista[i]
        indeks += 1
print("Najwieksza:", najwieksza)
print("Indeks:", indeks)



