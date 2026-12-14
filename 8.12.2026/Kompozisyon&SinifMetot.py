
class Kutuphane:
    def __init__(self):
        pass

class Kitap(Kutuphane):
    def __init__(self,baslik,yazar,odunc_alindi=False):
        super.__init__()
        
        self.baslik=baslik
        self.yazar=yazar
        self.odunc_alindi=odunc_alindi

    def kitap_ekle(self,kitap):
        pass
    def odunc_ver(self,baslik):
        pass
    def iade_et(self,baslik):
        pass
    def musait_kitaplar(self):
        pass