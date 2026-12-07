def wczytaj_wynik():
    while True:
        wynik = int(input())
        if 0 <= wynik <= 100:
            return wynik
        print("niepoprawny wynik")

n = int(input())
wyniki = []
for _ in range(n):
    wyniki.append(wczytaj_wynik())

print(f"Wyniki: {wyniki}")