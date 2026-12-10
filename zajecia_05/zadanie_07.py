def dodatnie(liczby):
    wynik = []
    for liczba in liczby:
        if liczba > 0:
            wynik.append(liczba)
    return wynik

n = int(input())
lista_liczb = []
for i in range(n):
    lista_liczb.append(int(input()))

przefiltrowane = dodatnie(lista_liczb)

print(f"Oryginalna: {lista_liczb}")
print(f"Dodatnie: {przefiltrowane}")