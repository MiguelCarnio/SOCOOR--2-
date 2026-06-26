import json
with open("perguntas.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)#json definição
escolhas=[["Engenheiro de Dados",0],["Analista de Dados",0], ["Ciêntista de Dados", 0], ["Arquiteto de dados", 0], ["Engenheiro de Machine Learning", 0]] #lista de escolhas e contagem de votos

def verificar(n): #define a função verificar que recebe um número n como argumento
    num=n-1
    escolhas[num][1]+=1

def perguntes(n):#define a função perguntes que recebe um número n como argumento
    pergunta1 = next(item for item in dados if item["pergunta"] == n)
    for i in range(0,6):
        print(pergunta1["textos"][i])

    
def main():#define a função main
    for i in range(1,11):
        print("==================//=================")
        perguntes(i)
        opcao=int(input("Qual se adequa mais a voce: "))
        verificar(opcao)
        ordenado = sorted(escolhas, key=lambda x: x[1], reverse=True)
        maiores=ordenado[:2]
        maior=maiores[0]
        print(f"A carreira que mais se adequa a você é:  {maior[0]} com {maior[1]} votos")

def iniciar():#define a função iniciar
     while (True):
        inicio = input("Escolha uma opção: 1-Iniciar 0-Fechar: ")
        if (inicio == "1"):
            print("Iniciando o questionário...")
            main()
        elif (inicio == "0"):
            print("Fechando o programa...")
            break
        else:
            print("Opção inválida. Por favor, escolha 1 para iniciar ou 0 para fechar.")  
        
iniciar()







