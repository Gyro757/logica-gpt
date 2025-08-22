num_alunos = int(input("Digite o número de alunos: "))
soma_medias = 0

for i in range(num_alunos):
    print(f"Aluno {i+1}")
    nome = input("Nome do aluno: ")

    # Pega as 3 notas sem usar lista e append
    nota1 = float(input(f"Digite a 1ª nota de {nome}: "))
    nota2 = float(input(f"Digite a 2ª nota de {nome}: "))
    nota3 = float(input(f"Digite a 3ª nota de {nome}: "))

    media = (nota1 + nota2 + nota3) / 3
    soma_medias += media

    if media >= 7.0:
        status = "APROVADO ✅"
    else:
        status = "REPROVADO ❌"

    print(f"Aluno: {nome}")
    print(f"Notas: {nota1}, {nota2}, {nota3}")
    print(f"Média: {media:.2f}")
    print(f"Situação: {status}")

media_geral = soma_medias / num_alunos
print("=== RESULTADO FINAL DA TURMA ===")
print(f"Média geral da turma: {media_geral:.2f}")