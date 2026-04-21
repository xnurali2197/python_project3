class Avto:
    klass_atribut = "Avto klassi"

    def __init__(self, rang, yili, modeli):
        self.rang = rang
        self.yili = yili
        self.modeli = modeli

    def info(self):
        return f"Rangi: {self.rang}, Yili: {self.yili}, Modeli: {self.modeli}"

class Sedan(Avto):
    def __init__(self, rang, yili, modeli, eshik_soni):
        super().__init__(rang, yili, modeli)
        self.eshik_soni = eshik_soni

    def info(self):
        return f"{super().info()}, Eshik soni: {self.eshik_soni}"

class Sportcar(Avto):
    def __init__(self, rang, yili, modeli, tezlik):
        super().__init__(rang, yili, modeli)
        self.tezlik = tezlik

    def info(self):
        return f"{super().info()}, Tezlik: {self.tezlik}"

avto1 = Avto("Qizil", 2020, "Lexus")
avto2 = Sedan("Ko'k", 2019, "Toyota", 4)
avto3 = Sportcar("Qora", 2021, "Ferrari", 320)

print(avto1.info())
print(avto2.info())
print(avto3.info())

print(avto1.klass_atribut)
print(avto2.klass_atribut)
print(avto3.klass_atribut)

Avto.klass_atribut = "Yangi klass atribut"
print(avto1.klass_atribut)
print(avto2.klass_atribut)
print(avto3.klass_atribut)

avto1.atribut = "Instance atribut"
print(avto1.atribut)
try:
    print(avto2.atribut)
except AttributeError:
    print("avto2 instance atributiga ega emas")
try:
    print(avto3.atribut)
except AttributeError:
    print("avto3 instance atributiga ega emas")

try:
    print(Avto.atribut)
except AttributeError:
    print("Avto klassi atributiga ega emas")

class Talaba:
    klass_atribut = "Talaba klassi"

    def __init__(self, ism, familiya, yoshi):
        self.ism = ism
        self.familiya = familiya
        self.yoshi = yoshi

    def info(self):
        return f"Ism: {self.ism}, Familiya: {self.familiya}, Yoshi: {self.yoshi}"

talaba1 = Talaba("Ali", "Aliyev", 20)
talaba2 = Talaba("Vali", "Valiyev", 22)

print(talaba1.info())
print(talaba2.info())

print(talaba1.klass_atribut)
print(talaba2.klass_atribut)

Talaba.klass_atribut = "Yangi klass atribut"
print(talaba1.klass_atribut)
print(talaba2.klass_atribut)

talaba1.atribut = "Instance atribut"
print(talaba1.atribut)
try:
    print(talaba2.atribut)
except AttributeError:
    print("talaba2 instance atributiga ega emas")

try:
    print(Talaba.atribut)
except AttributeError:
    print("Talaba klassi atributiga ega emas")