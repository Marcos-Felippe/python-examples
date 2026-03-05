from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    navegador = p.chromium.launch(headless=False)
    pagina = navegador.new_page()
    pagina.goto("https://login.sis.puc-campinas.edu.br/login?not_authenticated&returnUrl=https://arealogada.sis.puc-campinas.edu.br/#/")
    pagina.fill('xpath=//*[@id="txtLogin"]', "21943550")
    pagina.fill('xpath=//*[@id="txtSenha"]', '220903mf')
    pagina.locator('xpath=//*[@id="login"]').click()
    time.sleep(10)