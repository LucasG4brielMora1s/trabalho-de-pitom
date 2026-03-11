#Calculadora de Aprovação Escoloar 

nome = input("Digite o nome do estudante: ")

soma_notas = 0
quantidade_trimestre = 3
meta_aprovacao = 180

#Coleta as notas 
for i in range(1, quantidade_trimestre + 1):
    nota = float(input("Informe a nota {i}º periodo: "))
    soma_notas +=nota

print("-" * 30)
print(f"Estudante: {nome}")
print(f"Pontuacao Total: {soma_notas}")

#Verifica o Status de aprovação
if soma_notas >= meta_aprovacao:
    print("Status: APROVADO! Parabens!")
else:
    pontos_faltantes = meta_aprovacao - soma_notas
    print("Status: REPROVADO! Te vejo ano que vem!")
    print(f"Faltaram {pontos_faltantes} pontos para atingir o minimo de {meta_aprovacao}.")