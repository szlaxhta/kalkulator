import logging

logging.basicConfig(level=logging.INFO, format='%(message)s')

def pobierz_liczby(czy_wiele=False):
    liczby = []
    while True:
        wejscie = input("Podaj liczbe (lub 'koniec'): " if czy_wiele else "Podaj liczbe: ")
        if czy_wiele and wejscie.lower() == 'koniec':
            if len(liczby) >= 2: break
            continue
        try:
            liczby.append(float(wejscie))
            if not czy_wiele and len(liczby) == 2: break
        except ValueError:
            pass
    return liczby

def kalkulator():
    print("1 Dodawanie, 2 Odejmowanie, 3 Mnozenie, 4 Dzielenie")
    wybor = input("Wybierz: ")
    if wybor not in ['1', '2', '3', '4']: return

    liczby = pobierz_liczby(wybor in ['1', '3'])
    mapa = {'1': "Dodaje", '2': "Odejmuje", '3': "Mnoze", '4': "Dziele"}
    
    logging.info(f"{mapa[wybor]} {', '.join(map(str, liczby))}")

    if wybor == '1':
        wynik = sum(liczby)
    elif wybor == '2':
        wynik = liczby[0] - liczby[1]
    elif wybor == '3':
        wynik = 1
        for n in liczby: wynik *= n
    elif wybor == '4':
        if liczby[1] == 0: return print("Blad: 0")
        wynik = liczby[0] / liczby[1]

    print(f"Wynik: {wynik:.2f}")

if __name__ == "__main__":
    kalkulator()
    