precos = (15, 25, 10, 40, 50, 8)
def analisar_precos(precos):
    total = 0
    quantidade = 0

    for preco in precos:
        if preco >= 20:
            total = total + preco
            quantidade = quantidade + 1

    return total, quantidade

resultado_total, resultado_quantidade = analisar_precos(precos)

print(resultado_total)      
print(resultado_quantidade) 
