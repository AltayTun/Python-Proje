class Calisan():
    def __init__(self,isim,maas):
        self.isim=isim
        self.maas=maas
    def yillikGelir(self):
        yillik_maas = self.maas * 12
        return yillik_maas
    
class Yazilimci(Calisan):
    def __init__(self,isim,maas):
        super().__init__(isim,maas)
        self.diller=[]

    def dil(self):
        dil=input("Bildiğiniz dilleri yazın").lower()
        self.diller.append(dil)
        return self.diller
    
    def yillikGelir(self,prim):
        for dil in self.diller: 
            self.maas+=(self.maas*12)+(len(dil)*prim)
        return self.maas
    
class Yonetici(Calisan):
    def __init__(self,isim,maas,ekip_buyuklugu):
        super().__init__(isim,maas)
        self.ekip_buyuklugu=ekip_buyuklugu
    def yillikGelir(self,prim):
        for dil in self.diller: 
            self.maas+=(self.maas*12)+(len(dil)*prim)
        return self.maas

a=Calisan("emre",1000)
b=Yazilimci("altun",5000)
c=Yonetici("çağatay",10000,10)

print(a.yillikGelir())
print(b.yillikGelir(100))
print(c.yillikGelir(200))
