#Otopark ve Araç takip

class Arac:
    def __init__(self,plaka, arac_tipi, saatlik_ucret=100):
        self.plaka=plaka
        self.arac_tipi=arac_tipi
        self.saatlik_ucret=saatlik_ucret

class Otopark:
    def __init__(self,kapasite=10):
        self.kapasite=kapasite
        self.park_halindekiler=[]

    def arac_al(self,arac): 
        if len(self.park_halindekiler) >= self.kapasite:
            print("Kapasite dolu, aracınız alınamadı.")
            return

        for park in self.park_halindekiler:
            if park.plaka == arac.plaka:
                print("Bu plakalı araç zaten otoparkta mevcut.")
                return

        self.park_halindekiler.append(arac)
        print("Aracınız park edildi.")

    def arac_cikar(self,plaka,sure_saati):
        for arac in self.park_halindekiler:
            if arac.plaka == plaka:
                toplam=arac.saatlik_ucret*sure_saati
                self.park_halindekiler.remove(arac)
            return toplam

            

    def musait_yer_sayisi(self):
        pass
        
a=Arac("54AAH748","BMW",100)
b=Otopark()
b.arac_al(a)
b.arac_cikar(a,5)
