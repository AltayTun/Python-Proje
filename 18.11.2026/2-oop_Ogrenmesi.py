#Ortalama hesapı
class Ogrenci:
    def __init__(self, ad, vize, final):
        self.ad = ad
        self.vize = vize
        self.final = final
    def ortalama_hesapla(self):
        return (self.vize * 0.4) + (self.final * 0.6)

    def durum(self):
        ort = self.ortalama_hesapla()
        if ort >= 50:
            return "Geçti"
        else:
            return "Kaldı"

# ad = input("Öğrencinin adı: ")
# vize = float(input("Vize notu: "))     
# final = float(input("Final notu: "))
# ogr = Ogrenci(ad, vize, final)

# print(f"Öğrenci: {ogr.ad}")
# print(f"Ortalama: {ogr.ortalama_hesapla():.2f}")
# print(f"Durum: {ogr.durum()}")


#Sayaç
class Sayac:
    def __init__(self,deger=0):
        self.deger=deger

    def artir(self):
        self.deger+=1
    def azalt(self):
        if self.deger > 0:
            self.deger -= 1
    def sifirla(self):
         self.deger=0
    def goster(self):
        return self.deger

say=Sayac(50)

say.artir()
print("Artırdıktan sonra:", say.goster())  # 51

say.azalt()
print("Azalttıktan sonra:", say.goster())  # 50

say.sifirla()
print("Sıfırladıktan sonra:", say.goster()) # 0

#Dikdörtgen

class Dikdortgen:
    def __init__(self,en,boy):
        self.en=en
        self.boy=boy

    def alan(self):
        return self.en*self.boy

    def cevre(self):
        return 2*(self.en + self.boy)

deger=Dikdortgen(10,20)

print("Alan",deger.alan())
print("Çevre",deger.cevre())

#Araba Hız Kontrolü

class Araba:
    def __init__(self,marka,hiz):
        self.marka=marka
        self.hiz=hiz

    def hizlan(self,miktar):
        self.hiz+=miktar
        return self.hiz

    def yavasla(self,miktar):
        if self.hiz<0:
            self.hiz=0
        elif self.hiz>0:
            self.hiz-=miktar
        return self.hiz

    def bilgi(self):
        print(f"Marka:{self.marka} Hız:{self.hiz}km/s")

ar=Araba("Bmw",260)

print("Marka",ar.marka)
print("Hizlan",ar.hizlan(30))
print("Yavasla",ar.yavasla(40))
ar.bilgi()


#Todo 

class Gorev:
    def __init__(self,baslik,tamamlandi=False):
        self.baslik=baslik
        self.tamamlandi=tamamlandi

    def tamamla(self):
        self.tamamlandi=True
        return self.tamamlandi
    def durum_yazdir(self):
        if self.tamamlandi==True:
            print("[X]")
        else:
            print("[]")

g=Gorev("Deneme")
g.durum_yazdir()