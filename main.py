class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 50
    def comer(self):
        if self.hambre >= 0:
            self.hambre -= 10
        else:
            print("Lleno")

class Terrestre(Animal):
    def correr(self):
        print(f"{self.nombre} corre")

class Aereo(Animal):
    def volar(self):
        print(f"{self.nombre} vuela")

class Acuatico(Animal):
    def nadar(self):
        print(f"{self.nombre} nada")

prueba = Acuatico("Pescado")
prueba.nadar()