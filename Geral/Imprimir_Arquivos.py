import win32print
import win32api
import os

# Escolher qual impressora vamos usar
lista_impressoras = win32print.EnumPrinters(2)

#print(lista_impressoras)

# selecionando qual impressora utilizar
impressora = lista_impressoras[2]

# passando o nome da impressora a ser utilizada
win32print.SetDefaultPrinter(impressora[2])

# Mandar imprimir todos os arquivos de uma pasta
caminho = r"C:\Users\User\Downloads\Imprimir"
lista_arquivos = os.listdir(caminho)

# https://docs.microsoft.com/en-us/windows/win32/api/shellapi/nf-shellapi-shellexecutea
for arquivo in lista_arquivos:
    win32api.ShellExecute(0, "print", arquivo, None, caminho, 0)

