import cv2
import numpy as np
import matplotlib.pyplot as plt

imagen = cv2.imread("imagen.jpn", cv2.IMREAD_GRAYSCALE)

if imagen is None:
    print("Error: No se pudo cargar la imagen.")
    exit()

matriz = np.array(imagen)

filas = len(matriz)
columnas = len(matriz[0])

matriz_volteada = np.zeros((filas, columnas), dtype=np.uint8)

for i in range(filas):
    for j in range(columnas):
        matriz_volteada[i][j] = matriz[i][columnas - 1 - j]

plt.figure(figsize=(1024,1595))

plt.subplot(1,2,1)
plt.imshow(matriz, cmap="gray")
plt.title("Imagen Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(matriz_volteada, cmap="gray")
plt.title("Imagen Volteada Horizontalmente")
plt.axis("off")

plt.show()