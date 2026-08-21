#Exercicio 1
print("Seja bem vindo ao aluguel de carros!")
dias = int(input("Quantos dias você alugou o carro? "))
km = float(input("Quantos km você andou?"))
valor_dias = dias * 90
if km <= 100:
    valor = km * 0.15 + valor_dias
    print(f"O valor a ser pago será {valor}")
    
elif km > 100:
    valor = km * 0.20 + valor_dias
    print(f"O valor a ser pago será {valor}")



#Exercicio 2
numeros = [12, 5, 8, 21, 14, 3, 10, 7]
pares = []

for num in numeros:
    if num % 2 == 0:
        pares.append(num)


media = sum(pares) / len(pares)
print(f"pares: {pares}")
print(f"Média dos pares {media:.2}")


#Exercicio 3
produto={"nome": "Teclado mecânico" , "preco": 200.0 "Estoque": 15, "categoria": "Perifericos"}

def aplicar_desconto(item, porcentagem):
    item["categoria"] = item ["preco"]
    item["preco"] -= item["preco"] * (porcentagem / 100)
    print(f"O produto {item['nome']} agora custa R$ {item 
    ['preco'] :.2f}! e a categoria {item['categoria']}")

aplicar_desconto(produto, 10).


