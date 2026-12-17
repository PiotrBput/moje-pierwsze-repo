n = int(input("Wpisz liczbe uczestników: "))

if n <= 20:
    print("Wystarczy miejsc")
else:
    print("Za mało miejsc")
    print("Brakuje miejsc:", n - 20)