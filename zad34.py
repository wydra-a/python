n = int(input())
liczby = []
for _ in range(n):
    element = int(input())
    liczby.append(element)
suma = 0
for liczba in liczby:
    suma += liczba
srednia = suma / len(liczby)
print("Suma:", suma)
print("Średnia:", srednia)