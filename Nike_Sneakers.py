from pprint import pprint


def beolvas():
    with open('Nike_shoes_2023-04-16.csv', 'r') as forrasfajl:
        cipok = []
        for sor in forrasfajl:
            sor = sor.strip().split(',')
            cipo = {'title': sor[1],
                    'color': sor[4],
                    'full price': (sor[5]),
                    'current price': sor[6],
                    'publish date': sor[9].split('T')[0]}
            cipok.append(cipo)
        del (cipok[0])
    return cipok


def kiir():
    print('Válassz, melyik szempont alapján rendezzem a cipőket!')
    print('1 - title')
    print('2 - color')
    print('3 - full price')
    print('4 - current price')
    print('5 - publish date')
    return int(input('Add meg a lehetőség számát!\t'))


def main():
    cipok = beolvas()
    szempont = kiir()
    szempontok = {1: ('title', str),
                  2: ('color', str),
                  3: ('full price', float),
                  4: ('current price', float),
                  5: ('publish date', str)}
    if szempont < 6:
        kulcs, tipus = szempontok[szempont]
        pprint(sorted(cipok, key=lambda cipo: tipus(cipo[kulcs])))
    else:
        print('Érvénytelen szempont! Program vége!')


main()
