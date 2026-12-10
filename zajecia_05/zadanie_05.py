def czy_parzysta(liczba):
    return liczba % 2 == 0

n = int(input())

if czy_parzysta(n):
    print("True")
else:
    print("False")