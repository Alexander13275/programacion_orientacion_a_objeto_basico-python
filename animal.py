#Alexander Jimenez  

class Animal:
    #Atributos = Variables
    #Constructor
    #Métodos


    #Declarar atributos = propiedades = variable
    nombre = None
    edad = None
    especie = None
    color = None

    #Constructor
    def __init__(self, nombre, edad, especie, color):
        self.nombre = nombre 
        self.edad = edad
        self.especie = especie
        self.color = color

    #Crear Métodos
    def comer(self):
        print("Estoy Comiendo")

    def hacer_sonido(self):
        print("estoy un sonido")

    def dormir(self):
        print("Estoy Duermiendo 😴😴😴")    

