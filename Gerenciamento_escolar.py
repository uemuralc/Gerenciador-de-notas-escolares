import json
class Alunos:
    def __init__(self, nome, matricula, nota):
        self.nome = nome
        self.matricula = matricula
        self.nota = nota

    def para_dicionario(self):
        return {
            'nome': self.nome,
            'matricula': self.matricula,
            'nota': self.nota
        }

class GerenciadorAcademico:
    def __init__(self, arquivo = 'alunos.json'):
        self.arquivo = arquivo
        self.alunos = self.carregar_dados()

    def carregar_dados(self):
        try:
            with open(self.arquivo, 'r', encoding='utf-8') as arquivo:
                return json.load(arquivo)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        
    def cadastrar_alunos(self):
        qtd = int(input('Qual a quantidade de alunos você deseja cadastrar? '))
        
        for i in range(qtd):
            print(f'\nAluno {i + 1}:')
            nome = input('Nome: ')
            matricula = int(input('Matricula: '))
            nota = float(input('Nota: '))

            novo_aluno = Alunos(nome, matricula, nota)
            self.alunos.append(novo_aluno.para_dicionario())
        
        self.salvar_no_arquivo()

    def salvar_no_arquivo(self):
        with open(self.arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.alunos, f, indent=4, ensure_ascii=False)
        print("Dados salvos com sucesso!")

if __name__ == "__main__":
    gerenciador = GerenciadorAcademico()
    gerenciador.cadastrar_alunos()