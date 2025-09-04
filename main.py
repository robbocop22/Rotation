from rotacion import rotar
import numpy as np

def main():
    x = float(input("Ingresa coordenada X: "))
    y = float(input("Ingresa coordenada Y: "))
    z = float(input("Ingresa coordenada Z: "))

    ang_gra = float(input("Ingresa el ángulo en grados: "))
    theta = np.deg2rad(ang_gra) 


    eje = input("Eje de rotación (x, y, z): ")

    resultado = rotar(x, y, z, theta, eje)

    print("Punto rotado:", resultado)

if __name__ == "__main__":
    main()