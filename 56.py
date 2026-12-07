def suma_liczba(liczby) :
    suma = 0
    for element in liczby:
        suma += element
    return suma

n = int(input())
dane = []
for _ in range(n):
    dane.append(int(input()))
wynik = suma_liczba(dane)
print(wynik)