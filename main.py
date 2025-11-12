import pytesseract
import cv2
from src.preprocess import juntion
closing, opening = juntion()
import numpy as np

def main():
    #ler a imagem
    image = cv2.imread('data/nota.jpg') 

    #caminho do tesseract no sistema
    caminho = r'C:\Users\labatista\AppData\Local\Programs\Tesseract-OCR'
    pytesseract.pytesseract.tesseract_cmd = caminho + r'\tesseract.exe'

    #tesseract extrai texto de imagem original
    print("Texto extraído da imagem original:")
    text = pytesseract.image_to_string(image, lang='por')
    print(text)

    print("Texto extraído da imagem com fechamento:")
    text_closing = pytesseract.image_to_string(closing, lang='por')
    print(text_closing)

    print("Texto extraído da imagem com abertura:")
    text_opening = pytesseract.image_to_string(opening, lang='por')
    print(text_opening)

    #abrir imagem em uma janela
    cv2.imshow('imagem original', image)
    cv2.imshow('Abertura', opening.astype(np.uint8))
    cv2.imshow('Fechamento', closing.astype(np.uint8)) #converter para uint8 para exibir corretamente 
    cv2.waitKey(0) #espera até que uma tecla seja pressionada
    cv2.destroyAllWindows() #fecha a janela da imagem

if __name__ == '__main__':
    main()