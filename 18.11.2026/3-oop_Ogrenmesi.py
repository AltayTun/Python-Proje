#Kütüphane Rafı
class Kitap:
    def __init__(self,ad, yazar, odunc_alindi_mi=False):
        self.ad=ad
        self.yazar=yazar
        self.odunc_alindi_mi=odunc_alindi_mi

class Kutuphane:
    def __init__(self):
        self.kitaplar=[]

    def kitap_ekle(self,kitap):
        for kit in self.kitaplar:
            if kit.ad==kitap.ad:
                print("Eklemek istediğiniz kitap mevcut")
                return
        self.kitaplar.append(kitap)
        print(f"{kitap.ad} kütüphaneye eklendi")

    def odunc_ver(self,kitap_adi):
        for kit in self.kitaplar:
            if kit.odunc_alindi_mi==False and kit.ad==kitap_adi:
                kit.odunc_alindi_mi=True
                print(f"{kitap_adi} adlı kitap verildi")
    def iade_et(self,kitap_adi):
        for kit in self.kitaplar:
            if kit.odunc_alindi_mi==True and kit.ad==kitap_adi:
                kit.odunc_alindi_mi=False
                print(f"{kitap_adi} adlı kitap iade edildi")

    def musait_kitaplari_listele(self,):
        for kit in self.kitaplar:
            if not kit.odunc_alindi_mi:
                print(kit.ad,kit.yazar,kit.odunc_alindi_mi)

ki=Kitap("Deneme","Emre")
ku=Kutuphane()

ku.kitap_ekle(ki)
ku.odunc_ver("Deneme")
ku.iade_et("Deneme")
ku.musait_kitaplari_listele()

#Basit Bütçe / Harcama Takibi
class Harcama:
    def __init__(self,baslik, tutar, kategori):
        self.baslik=baslik
        self.tutar=tutar
        self.kategori=kategori

class Cuzdan:
    def __init__(self,bakiye=0,):
        self.bakiye=bakiye
        self.harcamalar=[]

    def bakiye_ekle(self,miktar):
        self.bakiye+=miktar
        return self.bakiye
    def harcama_yap(self,harcama_nesnesi):
        if self.bakiye>=harcama_nesnesi.tutar:
            self.bakiye-=harcama_nesnesi.tutar
            self.harcamalar.append(harcama_nesnesi)
        else:
            print("Yetersiz bakiye")

    def kategori_toplami(self,kategori):
        toplam=0
        for harca in self.harcamalar:
            if harca.kategori==kategori:
                toplam+=harca.tutar
        return toplam

a=Harcama("Elektrik",120,"fatura")
b=Cuzdan(600)
print(b.bakiye_ekle(400))
print(b.harcama_yap(a))
print(b.kategori_toplami(a.kategori))

#Caliisan Yönetici kontrolü
class Calisan:
    def __init__(self,ad,maas):
        self.ad=ad
        self.maas=maas

    def zam_yap(self,oran):
        self.oran=oran
        self.maas+=self.maas*oran/100
        return self.maas
    def bilgi(self):
        return f"Çalışan girişi yapıldı hoşgeldin {self.ad} Maaşınız:{self.maas}"

class Yonetici(Calisan):
    def __init__(self, ad, maas,ekip_buyuklugu):
        super().__init__(ad, maas)
        self.ekip_buyuklugu=ekip_buyuklugu

    def prim(self,ek_tutar):
        self.maas+=ek_tutar
        return self.maas
    
    def bilgi(self):
        return f"Yönetici girişi yapıldı hoşgeldin {self.ad} Maaşınız:{self.maas} Yönettiğiniz ekip büyüklüğü:{self.ekip_buyuklugu}"
    

a=Calisan("Emre",28000)
b=Yonetici("Çağatay",100000,100)

print(a.zam_yap(15))
print(a.bilgi())

print(b.prim(20000))
print(b.bilgi())

#Sipariş ve ödeme durumu

class Siparis:
    def __init__(self,siparis_no, tutar, durum="Hazırlanıyor"):
        self.siparis_no=siparis_no
        self.tutar=tutar
        self.durum=durum
    def kargola(self):
        if self.durum=="Hazırlanıyor":
            self.durum="Kargolandı"
        return self.durum

    def teslim_et(self):
        if self.durum=="Kargolandı":
            self.durum="Teslim Edildi"
        return self.durum
    def iptal(self):
        if self.durum=="Teslim Edildi":
            print("Teslim Edilen kargo iptal edilemez")
        else:
            print("Kargonuz iptal edildi")
        return

a=Siparis(1234,400)

print(a.kargola())
print(a.teslim_et())
print(a.iptal())


#Basit Oyun Karakteri
class Karakter:
    def __init__(self,isim, saldiri_gucu,can=100):
        self.isim=isim
        self.saldiri_gucu=saldiri_gucu
        self.can=can

    def saldir(self,hedef_karakter):
        if hedef_karakter.can>0:
            hedef_karakter.can-=self.saldiri_gucu
            print(f"Karakterinizin canı  -{hedef_karakter.can} azaldı son durum:{hedef_karakter.can}")
        else:
            hedef_karakter.can=0
            print("Karakter Öldü")
        return
    def iyiles(self,miktar):
        self.can += miktar
        if self.can > 100:
            self.can = 100
            print(f"{self.isim} iyileşti, güncel can: {self.can}")
        return
    def hayatta_mi(self):
        if self.can>0:
            print("True")
        else:
            print("False")
        return
    
a=Karakter("Emre",50)
b=Karakter("Çağatay",80)
print(a.saldir(b))
print(a.iyiles(30))
print(a.hayatta_mi())
