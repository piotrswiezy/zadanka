def suma_cyfr(liczba):
    wynik = 0
    for cyfra in str(liczba):
        wynik += int(cyfra)
    return suma_cyfr(wynik) if wynik > 9 else wynik

print(suma_cyfr(5656565657))