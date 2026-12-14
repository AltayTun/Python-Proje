class BankaHesabi:
    def __init__(self,sahip,bakiye=0):
        self.sahip=sahip
        self.bakiye=bakiye

    def para_yatir(self,miktar):
        self.bakiye+=miktar

    def para_cek(self,miktar):
        self.bakiye-=miktar

    def ozet(self):
        return f"{self.sahip} bakiyeniz {self.bakiye}"

BankaHesabi("emre")



