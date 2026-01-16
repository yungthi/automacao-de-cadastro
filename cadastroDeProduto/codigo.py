import pyautogui
import time 

#passo 1 entrar no sistema da empresa
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.press("win")
pyautogui.write("edge")
pyautogui.press("enter")

pyautogui.write(link)
pyautogui.press("enter")
#fazer uma pausa maior pro site carregar
time.sleep(3)

#passo 2 fazer login
pyautogui.click(x=614, y=370) #clicar no campo de email
pyautogui.write("seuemail@gmail.com")#digitar o email

#passar para o campo de senha
pyautogui.press("tab")
#digitar a senha
pyautogui.write("123")

#apertar o login
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(4) #fazer uma pausa maior pro site carregar

#passo 3 abrir a base de dados (importar o arquivo)
import pandas 

tabela = pandas.read_csv("produtos.csv")
#print(tabela)

for linha in tabela.index:
#passo 4 cadastrar um produto 
    pyautogui.click(x=682, y=254) #clicar no campo do codigo
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo

    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preço

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter") #clicou no enviar

  
    pyautogui.scroll(5000) #voltar para o inicio da tela
#passo 5 repetir o passo 4 ate acabar a lista de produtos













#pyautogui.write -> escreve
#pyautogui.click -> clica
#pyautogui.press -> aperta uma tecla
#pyautogui.hotkey -> aperta um atalho 