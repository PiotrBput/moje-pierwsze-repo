n = int(input("Podaj liczbę studentów: "))
wyniki = []

for i in range(n):
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    wyniki.append(wynik)

p = int(input("Próg: "))
suma = 0
ilość = 0

for i in range(len(wyniki)):
    liczba = wyniki[i]
    if liczba >= p:
        suma += liczba
        ilość += 1

print("Wyniki:", wyniki)
print("Co najmniej próg:", ilość)
print("Suma wyników:", suma)