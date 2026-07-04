import cv2
import numpy as np
import matplotlib.pyplot as plt

def convertir_grises(imagen):
    filas = len(imagen)
    columnas = len(imagen[0])

    grises = np.zeros((filas, columnas), dtype=np.uint8)

    for i in range(filas):
        for j in range(columnas):
            
            B = imagen[i][j][0]
            G = imagen[i][j][1]
            R = imagen[i][j][2]
            gris = int(R * 0.2989 + G * 0.5870 + B * 0.1140)

            grises[i][j] = gris

    return grises


imagen = cv2.imread("imagen.jpg")

if imagen is None:
    print("Error: No se pudo cargar la imagen.")
    exit()

imagen_rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

imagen_gris = convertir_grises(imagen)

plt.figure(figsize=(1024,1595))

plt.subplot(1,2,1)
plt.imshow(imagen_rgb)
plt.title("Imagen a Color")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(imagen_gris, cmap="gray")
plt.title("Escala de Grises")
plt.axis("off")

plt.show()