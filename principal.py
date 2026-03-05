#Alexander jimenez 
from perro import Perro
from gato import Gato


def principal():
    print("=========================================")
    print("Alexander Jimenez")
    print("PROGRAMACION ORIENTADA A OBJETOS ")
    print("=========================================")

    perrito = Perro("Lucas",1,"Chusco","Negro")
    print(perrito.nombre)
    print(perrito.edad)
    print(perrito.especie)
    print(perrito.color)
    

    perrito2 = Perro("Boby",2,"Salchicha","Blanco")
    print(perrito2.nombre)
    print(perrito2.edad)
    print(perrito2.especie)
    print(perrito2.color)

    perrito2.comer()
    perrito2.dormir()
    perrito2.color1()


    gatito = Gato("Michi", 3, "Angora", "Blanco", 3)
    gatito.maullar()
    gatito.set_cantidad_patas(4)
    gatito.mostrar_cantidad_patas()



principal()    