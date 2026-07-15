##Class

class Stack:
    def __init__(self):
        #boş stack oluşturur
        self.elemanlar = []

    def push(self, eleman):
        # stack'e eleman ekler
        self.elemanlar.append(eleman)
    
    def pop(self):
        # tepedeki elemanı getirir
        self.elemanlar.pop()

    def peek(self):
        if self.bosMu():
            raise IndexError("Yigin bos!")
        
        self.elemanlar[-1]

    def bosMu(self):
        return len(self.elemanlar) == 0
    
    def elemanSayisi(self):
        return len(self.elemanlar)

    def __str__(self):
        return f"Yığın({self.elemanlar})"
    
    def yaz(self):
        print(self)

y = Stack()

print(y.elemanSayisi())

y.push(4)

y.yaz()


# DÖNÜŞÜMLER
setc = {0, 1, 2}
liste = list({1, 2, 3}) # set > list
print(liste)

tpl = tuple(setc)
print(tpl)

list2 = [("ad", "baris"), ("il", 7)]
sozluk = dict(list2)

print(sozluk)

kareler = [x**2 for x in range(2, 10)]
print(kareler)

ciftSozluk = {x: x*2 for x in range(1, 6)}
print(ciftSozluk)

otoListe = [x % 10 for x in kareler]
print(otoListe)

setc = {x % 3 for x in range(10)}
print(setc)

def bubbleSort(liste):
    n = len(liste)
    for i in range(n- 1):
        for j in range(n - i - 1):
            if liste[j] > liste[j+1]:
                liste [j], liste [j+1] = liste[j+1], liste[j]

        ilkEleman = liste[i]
        ikinciEleman = liste[i +1]
        if i >= n:
            break
        if ilkEleman > ikinciEleman:
            print(liste)
            liste[i] = ikinciEleman
            liste[i + 1] = ilkEleman
        print(liste)
    return liste
testListe = [1, 9, 6, 3]
sonuc = bubbleSort(testListe)

print(sonuc)

print(sorted(testListe))

testListe.sort()
print("2. sıralama:" , testListe)
testListe.sort(reverse=True)
print(testListe)

kisiler = [
    {"isim": "c", "sayi": 3},
    {"isim": "a", "sayi": 1},
    {"isim": "z", "sayi": 29}
]

siralanmis = sorted(kisiler, key=lambda x: x["sayi"], reverse=True)
print(siralanmis)