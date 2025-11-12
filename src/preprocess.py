import cv2
import numpy as np
import matplotlib.pyplot as plt


def juntion():
    # Ler a imagem
    img = cv2.imread('data/nota.jpg')

    # Converte a imagem para tons de cinza
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Aplica um leve desfoque Gaussiano para reduzir ruídos
    blur = cv2.GaussianBlur(img_gray, (3, 3), 1)

    # Aplica a limiarização adaptativa
    thresh = cv2.adaptiveThreshold( 
        blur,
        255, 
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        17, 5 
    )

    # Define o kernel (elemento estruturante) para operações morfológicas
    kernel = np.ones((2,2), np.uint8) 

    # Dilatação: expande regiões brancas (útil para conectar traços)
    dilation = cv2.dilate(thresh, kernel, iterations=2)
    # Erosão: encolhe regiões brancas (remove ruídos pequenos)
    erosion = cv2.erode(thresh, kernel, iterations=2)
    # Abertura: erosão seguida de dilatação (remove ruídos isolados)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    # Fechamento: dilatação seguida de erosão (preenche buracos pequenos)
    closing = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    return closing, opening
