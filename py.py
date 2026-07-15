print("hello world")
for i in range(10):
    if i % 2 == 0:
        print(i)
    elif i == 3:
        print (i, "bu 3 'tür.")
    else:
        print("Bu değer tek sayı: ",i)

liste = ["kedi", 4, True]
print("liste ", liste)
liste2 = [1, 3, 5, 7, 9,]
for i in liste2:
    print(i)

liste2.append("sonEleman")

liste2.insert(1, 2)

liste2.remove(7)

liste2.pop()
x = liste2.pop()
print(x)
print(liste2)

print(len(liste2))

liste2[2] = "3."

print(liste2)

liste2[len(liste2) -1] = "son eleman"

print(liste2[len(liste2) -1] )

print (bool(liste2))

print(liste2[1:3])

# TUPLE

tpl =(1, 3, 3, 3, 2, 4)
print(tpl)
print (tpl.count(3), "adet 3 var" )
print(tpl.index(3))


tpl2 = (5, )
print(tpl2[0])

tuple3 = ("fare" , "ekran", "klavye")
a, b, c = tuple3
print ( a, "-", b, "-", c)

# Dict - sözlük 

kisi = {
    "ad": "baris",
    "yas": "25",
    "il": "Antalya"
}
kisi ["meslek"] = " Yazilim "
print(kisi)

for a, b in kisi.items():
    print("Key: ", a, " - Value: ", b)

    print (kisi["ad"])
    print(kisi.get("soyad", "Soyad adında bir key bulunamadı!"))

    print(kisi.keys())
    print(kisi.values())

    kume = {3, 3, 5, 6, "test"}
    kume2 = {1, 3, "test2"}
    
    
    print(kume)
    print(kume2)
    print(kume | kume2)
    print(kume & kume2)
    print(kume - kume2)

    kume.discard(3)
    kume.add(33)
    print(kume)
    