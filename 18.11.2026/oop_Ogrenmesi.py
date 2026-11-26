#Banka Hesabı
class BankaHesabi:
    def __init__(self,sahip,bakiye=0):
        self.sahip=sahip
        self.bakiye=bakiye

    def para_yatir(self,miktar):
        self.bakiye+=miktar
        

    def para_cek(self,miktar):
        if miktar>self.bakiye:
            print("Bakiyeniz yetersiz")
        else:
            self.bakiye-=miktar
    def __str__(self):
        return f"Hesap Sahibi: {self.sahip}, Bakiye: {self.bakiye} "

print(BankaHesabi("emre",100))

#Kütüphane Takip Sistemi
class kitap:
    def __init__(self,ad,yazar,sayfa_sayisi,durum="rafta"):
        self.ad=ad
        self.yazar=yazar
        self.sayfa=sayfa_sayisi
        self.durum=durum

class kutuphane:
    def __init__(self):
        self.kitaplar=[]
    def kitap_ekle(self,kitap_nesnesi):
        self.kitaplar.append(kitap_nesnesi)

    def kitaplari_listele(self):
        return self.kitaplar

    def kitap_odunc_ver(self,kitap_adi):
        for kitap in self.kitaplar:
            if kitap.ad==kitap_adi:
                if kitap.durum=="ödünç alındı":
                    print(f"{kitap_adi} adlı kitap başarıyla ödünç verildi")
                else:
                    print("Bu kitap zaten ödünç alınmış")

                
kitap1 = kitap("Suç ve Ceza", "Dostoyevski", 500)
kutuphane_sistemi = kutuphane()
kutuphane_sistemi.kitap_ekle(kitap1)

for k in kutuphane_sistemi.kitaplari_listele():
    print(f"Kitap: {k.ad}, Yazar: {k.yazar}, Durum: {k.durum}")

kutuphane_sistemi.kitap_odunc_ver("Suç ve Ceza")

for k in kutuphane_sistemi.kitaplari_listele():
    print(f"Kitap: {k.ad}, Durum: {k.durum}")

#E-ticaret Sepeti

class urun:
    def __init__(self,ad, fiyat, stok):
        self.ad=ad
        self.fiyat=fiyat
        self.stok=stok

class sepet:
    def __init__(self):
        self.urunler=[]

    def urun_ekle(self,urun,adet):
        if adet <= 0:
            print("Adet 0'dan büyük olmalı.")
            return
        elif adet > urun.stok:
            print(f"{urun.ad} için yeterli stok yok stok: {urun.stok}")
            return
        self.urunler.append((urun, adet))
        print(f"{adet} adet {urun.ad} sepete eklendi.")

    def urun_cikar(self,urun):
        yeni_liste = []
        bulundu = False
        for u, adet in self.urunler:
            if u == urun:
                bulundu = True
            else:
                yeni_liste.append((u, adet))
        self.urunler = yeni_liste
        if bulundu:
            print(f"{urun.ad} sepetten çıkarıldı.")
        else:
            print(f"{urun.ad} sepette bulunamadı.")


    def toplam_tutar_hesapla(self):
        toplam = 0
        for u, adet in self.urunler:
            toplam += u.fiyat * adet
        return toplam

klavye = urun("Mekanik Klavye", 1500, 10)
mouse = urun("Oyuncu Mouse", 800, 5)

s = sepet()
s.urun_ekle(klavye, 2)
s.urun_ekle(mouse, 1)
print("Toplam Tutar:", s.toplam_tutar_hesapla())

s.urun_cikar(mouse)
print("Güncel Tutar:", s.toplam_tutar_hesapla())