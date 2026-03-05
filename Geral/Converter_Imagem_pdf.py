import os
from PIL import Image

# Convertendo apenas uma imagem:
# Abrir o arquivo
caminho = r'C:/Users/User/Downloads'
imagem = Image.open(f'{caminho}/print_teste.png').convert('RGB')


# Salvar o arquivo com outro formato
imagem.save(f'{caminho}/print_teste.pdf')


# Convertendo varias imagens:
lista_arquivo = os.listdir(caminho)

for arquivo in lista_arquivo:
    imagem = Image.open(f'{caminho}/{arquivo}').convert('RGB')
    imagem.save(f'{caminho}/{arquivo.replace("png", "jpg")}')
