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
        print(f"{self.nombre} esta corriendo")

class Aereo(Animal):
    def volar(self):
        print(f"{self.nombre} esta volando")

class Acuatico(Animal):
    def nadar(self):
        print(f"{self.nombre} esta nadando")

class Pato(Terrestre, Aereo, Acuatico):
    pass

#print("----MENU DE ANIMALES----")
#print("1) TERRESTRE")
#print("2) ACUATICO")
#print("3) AEREO")
#print("4) PATO")

while True:
    break
    try:
        while True:
            a = int(input("Ingrese la opcion y veremos que es lo que puede hacer: "))
            b = input("Ingrese el nombre que le quiere poner: ")
            if a == 1:
                terrestre = Terrestre(b)
                x = terrestre
                break
            elif a == 2:
                acuatico = Acuatico(b)
                x = acuatico
                break
            elif a == 3:
                aereo = Aereo(b)
                x = aereo
                break
            elif a == 4:
                pato = Pato(b)
                x = pato
                break
            else:
                print("Opcion no valida, debe ser del 1 al 4. Intente de nuevo por favor.")

        print("-------------------------")
        print("¿QUE QUIERES QUE HAGA?")
        print("-------------------------")
        print("1) Correr")
        print("2) Nadar")
        print("3) Volar")

        while True: 
            op = int(input("Ingrese su opcion: "))
            if op == 1:
                x.correr()
                break
            elif op == 2:
                x.nadar()
                break
            elif op == 3:
                x.volar()
                break
            else:
                print("Opcion del 1 al 3. Intente de nuevo por favor.")

        break
        
    except (AttributeError, ValueError):
            print("No puede hacer eso")

print("------------------------")
print("PRACTICA CON ARCHIVOS")
print("------------------------")
with open("texto.txt", "w") as archivo:
    archivo.write("Hola mundo\n")

with open("texto.txt", "a") as archivo:
    archivo.write("Aprendiendo a usar archivos")