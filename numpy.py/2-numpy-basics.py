import numpy as np
#1
birler=np.ones(int(3))
birler=np.linspace(0,10,5)
print(birler)

#2
dizi=np.array([35, 50, 72, 85, 95, 48])
print("Filtreleme",dizi[(dizi >= 50) & (dizi <= 85)])

#3
dizi=np.array([5, 12, 8, 15, 6])
print("Max:",np.argmax(dizi))
print("Min:",np.argmin(dizi))
print("Medyan:",np.median(dizi))
print("Standart Sapma:",np.std(dizi))

#4
dizi1=np.array([1, 2, 3, 4])
dizi2=dizi1.copy()

dizi2[3]=5
print(dizi1)
print(dizi2)

#5
random = np.random.default_rng(10)                        #seed
random=random.integers(1,100,size=(2,3)).flatten()
print(random)