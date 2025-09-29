nota = []
quantidade_alunos = input("quantidade_alunos há na turma?")
                              
for i in range("quantidade de alunos"):
    nota = float (input(f"digite a nota do aluno{i+1}:"))
    nota.append(nota)
if nota:
    media = sum(nota) / len(nota)
    print(f"\Na nota registrada foram:{nota}")
    print(f"A média de turma é:{media:.2f}")
else:
    print("nenhuma nota foi inserida.")
