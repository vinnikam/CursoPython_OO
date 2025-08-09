from Persona import Persona
#Author Vinni 2025

#Funcion principal
def main():
    print(f'Iniciando programa ')
    nombre = input("Digite un nombre : ")
    edad = input("Digite una edad : ")
    # Crear una persona
    persona3 = Persona()
    persona3.edad = edad ;
    persona3.nombre = nombre


    print(f"{persona3.nombre} tiene {persona3.edad} años.")

# Inicio del programa principal
if __name__ == '__main__':
    main()

