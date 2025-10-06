# variavel

nome = input("digite o nome:  ")
idade = int(input("digite sua idade:  "))

notas = []

for i in range(2):
    nota = float(input(f"digite a {1+i}ª nota:  "))
    notas.append(nota) 

media = sum(notas) / len(notas)

if media >= 7:
    resultado = "Aprovado"

else: resultado = "Reprovado"

print(f"Olá aluno {nome}")
print(media)
print(resultado)