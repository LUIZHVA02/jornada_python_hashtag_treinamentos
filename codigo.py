# bibliotecas = pacotes de código
# pip install pyautogui
# Passo a passo do seu programa
# Passo 1: entrar no sistema da empresa
# Passo 2: Fazer login
# Passo 3: Abrir a base de dados
# Passo 4: Cadastrar 1 Produto
# Passo 5: Repetir o passo 4 até acabar a lista de produtos

import pyautogui
import time

sysLink = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
logUser = "luizhva@gmail.com"
logPass = "1234567890"

pyautogui.PAUSE = 2

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(x=850, y=450)
pyautogui.write(sysLink)
pyautogui.press("enter")
pyautogui.click(x=643, y=471)
pyautogui.write(logUser)
pyautogui.press("tab")
pyautogui.write(logPass)
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.click(x=819, y=325)
time.sleep(3)

print(pyautogui.position())
