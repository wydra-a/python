n = int(input())
liczby = []
for _ in range(n):
    element = int(input())
    liczby.append(element)
najwieksza = liczby[0]
for liczba in liczby:
    if liczba > najwieksza:
        najwieksza = liczba
print("Najwieksza:", najwieksza)