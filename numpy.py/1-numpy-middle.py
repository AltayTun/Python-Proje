import numpy as np
#Kampanya Fiyat Güncelleme & Özet
fiyatlar=np.random.default_rng(42)
fiyatlar_matrisi=fiyatlar.integers(10,50,size=(4,3))
guncel_fiyatlar=fiyatlar_matrisi+np.array([5, -3, 10])
sinirlandirilmis_fiyatlar=np.clip(guncel_fiyatlar,min=0,max=35)
print("Satır Toplamları:",sinirlandirilmis_fiyatlar.sum(axis=1))
print("Sütun Ortalamaları:",sinirlandirilmis_fiyatlar.mean(axis=0))

#Çoklu Filtreleme & Etiketleme
puanlar=np.random.default_rng(7)
puanlar_dizi=puanlar.integers(0,100,size=(15))
arada_olanlar=np.array(puanlar_dizi[(puanlar_dizi>=40) &(puanlar_dizi<=80)])
print("Adet:",np.size(arada_olanlar))
gecme_durumu=np.where(puanlar_dizi<50,"Kaldı",np.where(puanlar_dizi<=79,"Geçti",np.where(puanlar_dizi>=80,"Başarılı","Başarılı")))
print("Geçme durmu:",gecme_durumu)

#Matris Dönüşümü & Ekstrem Değer İndeksleri:
dizi=np.arange(1,25)
dizi_matris=dizi.reshape(4,6)
print("Max:",np.argmax(dizi_matris))
print("Min:",np.argmin(dizi_matris))
print("Medyan:",np.median(dizi_matris))
print("Standart Sapma:",np.std(dizi_matris))

#Kopya Güvenliği & Sütun Bazlı Ağırlıklandırma
adetler=np.random.default_rng(15)
adetler_matrisi=adetler.integers(0,6,size=(3,4))
yedek=adetler_matrisi.copy()
adetler_matrisi[0]=0
carpim=(yedek*np.array([100, 200, 150, 300])).sum(axis=1)
print(carpim)

#Karışık Koşul & İki Kriterli Seçim
olcum=np.random.default_rng(40)
olcum_matrisi=olcum.integers(-20,40,size=(5,4))
uc_sicakliklar=olcum_matrisi[(olcum_matrisi>=0)|(olcum_matrisi<=28)]
print(uc_sicakliklar)
ortalama_sicaklik=np.mean(uc_sicakliklar)
print(ortalama_sicaklik[ortalama_sicaklik>15]).sum()
