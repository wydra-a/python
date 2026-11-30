n = int(input())
liczby = []
for _ in range(n):
    element = int(input())
    liczby.append(element)
dodatnie = []
for liczba in liczby:
    if liczba > 0:
        dodatnie.append(liczba)
print("dodatnie", dodatnie)
print("liczba dodatnich:", len(dodatnie))