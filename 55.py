def czy_parzysta(liczba):
    return liczba % 2 == 0

x = int(input())

if czy_parzysta(x):
    print("parysta")
else:
    print("nieparzysta")