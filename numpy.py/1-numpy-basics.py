import numpy as np

#Dizi Oluşturma ve Temel Bilgiler
sayilar=np.arange(10,51,5)
print("Dizi:",sayilar)
print("Boyut sayısı:",sayilar.ndim)
print("Şekil:",sayilar.shape)
print("Eleman sayısı:",sayilar.size)
print("veri tipi:",sayilar.dtype)
print("Matris:",sayilar.reshape(3,3))

#Vektörel İşlemler ve Temel İstatistik
notlar = np.array([45, 78, 92, 60, 85, 53])
yeni_notlar=notlar+5
yeni_notlar=np.clip(yeni_notlar,min=0,max=100)     #Koşullu indekseleme ile
                                                   #yeni_notlar[yeni_notlar>100]=100
print("Notlar",yeni_notlar)
print("Ortalama:",np.mean(yeni_notlar))
print("En yüksek:",np.max(yeni_notlar))
print("En düşük:",np.min(yeni_notlar))

#İndeksleme, Dilimleme ve Koşullu Filtreleme
sayilar = np.array([12, 25, 7, 40, 18, 33, 9, 50])
print("İlk 3 eleman:",sayilar[0:3])
print("Son 2 eleman:",sayilar[-2:])
print("20'den büyük elemanlar:",sayilar[sayilar>20])

#reshape ile 2 Boyutlu Matris ve Satır/Sütun İşlemleri
sayilar=np.arange(1,13)
matris=sayilar.reshape(3,4)
print("Son:",matris)
print("Satır toplam:",matris.sum(axis=1))
print("Sütun ortalama:",matris.mean(axis=0))

#np.where ile Koşullu Değer Atama
sicakliklar = np.array([-3, 0, 14, 28, 35, 8, -1])
sicaklik=np.where(sicakliklar<0,"Don",np.where(sicakliklar>=25,"Sıcak","Normal"))
print("Sıcaklık durumu:",sicaklik)