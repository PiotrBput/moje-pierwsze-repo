def wczytaj_wynik():
    wynik = int(input())
    while wynik < 0 or wynik > 100:
        print("Niepoprawny wynik")
        wynik = int(input())
    return wynik
def suma_liczb(liczby):
    suma = 0
    for liczba in liczby:
        suma += liczba
    return suma
def srednia(wyniki):
    return suma_liczb(wyniki) / len(wyniki)
def liczba_zaliczen(wyniki):
    licznik = 0
    for wynik in wyniki:
        if wynik >= 50:
            licznik += 1
    return licznik
n = int(input())
wyniki = []
for i in range(n):
    wyniki.append(wczytaj_wynik())

print(f"Wyniki: {wyniki}")
print(f"Średnia: {srednia(wyniki)}")
print(f"Liczba zaliczeń: {liczba_zaliczen(wyniki)}")