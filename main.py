from Persona import Persona
#Author Vinni 2025

#Funcion principal
def main():
    print(f'Iniciando programa ')  # Press Ctrl+F8 to toggle the breakpoint.
    nombre = input("Digite un nombre :")
    edad = input("Digite una edad :")
    # Crear una persona
    persona1 = Persona()
    persona1.edad = edad;
    persona1.nombre = nombre;

    print(f"{persona1.nombre} tiene {persona1.edad} años.")

# Inicio del programa principal
if __name__ == '__main__':
    main()

