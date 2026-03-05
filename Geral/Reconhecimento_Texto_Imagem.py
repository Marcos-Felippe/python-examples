import pytesseract
import cv2

# Necessario fazer a configuração do Tesseract na primeira vez:
# 1 - fazer instalação para windows do tesseract:
#   https://stackoverflow.com/questions/50951955/pytesseract-tesseractnotfound-error-tesseract-is-not-installed-or-its-not-i
#   executar o instalador do tesseract e copiar o caminho onde foi instalado;
# 2 - instalar outro idioma: https://github.com/tesseract-ocr/tessdata;
# 3 - adicionar o pacote do novo idioma na pasta tessdata dentro da pasta Tesseract-OCR;
# 4 - rodar pip install pytesseract;

# pegar linguas: print(pytesseract.get_languages())

# Pegando a imagem com opencv
imagem = cv2.imread("imagem.png")

# Configurando o tesseract
caminho = r"C:\Users\User\AppData\Local\Tesseract-OCR"
pytesseract.pytesseract.tesseract_cmd = caminho + r'\tesseract.exe'

# Lendo os textos da imagem
texto = pytesseract.image_to_string(imagem, lang="por")
print(texto)
