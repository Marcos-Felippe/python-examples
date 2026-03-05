import PySimpleGUI as sg
from cotacao import pegar_cotacao

layout = [
    [sg.Text("Pegar cotações")],
    [sg.InputText(key="nome_cotacao")],
    [sg.Button("Pegar Cotação"), sg.Button("Cancelar")],
    [sg.Text("", key="texto_cotacao")]
]

janela = sg.Window("Cotações", layout)

while True:
    evento, valores = janela.read()

    if evento == sg.WIN_CLOSED or evento == "Cancelar":
        break

    if evento == "Pegar Cotação":
        codigo_cotacao = valores["nome_cotacao"]
        cotacao = pegar_cotacao(codigo_cotacao)
        janela["texto_cotacao"].update(f"A cotação do {codigo_cotacao} é de R${cotacao}")

janela.close()


# Em um arquivo separado:
"""
import requests

def pegar_cotacao(codigo_moeda):
    try:
        requisicao = requests.get(f"https://economia.awesomeapi.com.br/last/{codigo_moeda}-BRL")
        requisicao_dic = requisicao.json()
        cotacao = requisicao_dic[f'{codigo_moeda}BRL']['bid']
        return cotacao
    except:
        print('Ocorreu um erro ao tentar pegar a cotação')
        return None
"""