# 🎓 Gerenciador Acadêmico CLI

Um sistema simples e eficiente de linha de comando (CLI) para cadastro e gerenciamento de notas e matrículas de alunos. Os dados são salvos de forma persistente utilizando o formato JSON.

## 🚀 O Problema que Resolve
Este script substitui anotações em papel ou planilhas pesadas por um sistema ágil de terminal. É ideal para situações em que um professor ou monitor precisa registrar alunos e notas em lote rapidamente, garantindo que os dados fiquem salvos localmente e não sejam perdidos ao fechar o programa.

## ✨ Funcionalidades (Features)
* **Cadastro em Lote:** O usuário define a quantidade de alunos que deseja cadastrar antes de iniciar o loop de inserção.
* **Persistência de Dados (Logging):** Salva as informações automaticamente no arquivo `alunos.json` com indentação estruturada.
* **Carregamento Inteligente (Prevenção de Perda de Dados):** Ao iniciar, o programa lê o arquivo JSON existente para anexar os novos alunos, evitando que dados antigos sejam sobrescritos.
* **Suporte a Caracteres Especiais:** Configuração nativa em `utf-8` para garantir que acentuações em nomes de alunos não sejam corrompidas.

## 🛠️ Tecnologias Utilizadas
* **Python 3.x:** Linguagem base.
* **json (Built-in):** Biblioteca padrão do Python para serialização e estruturação dos dados salvos no disco.

## ⚙️ Como Executar o Projeto

**1. Clone o repositório ou baixe o arquivo:**
```bash
git clone https://github.com/uemuralc/Gerenciador-de-notas-escolares.git
cd Gerenciador-de-notas-escolares
```

**2. Execute o programa:**

Este projeto utiliza apenas bibliotecas nativas do Python, portanto, não é necessário rodar o pip install.

```Bash
python Gerenciamento_escolar.py
```

## 📂 Exemplo da Estrutura dos Dados (`alunos.json`)

**Quando o programa é executado e os alunos são cadastrados, o sistema gera (ou atualiza) automaticamente um arquivo JSON com a seguinte estrutura:**

```json
[
    {
        "nome": "Lucas",
        "matricula": 12345,
        "nota": 10.0
    },
    {
        "nome": "Allan",
        "matricula": 54321,
        "nota": 8.0
    },
    {
        "nome": "Taylor",
        "matricula": 14567,
        "nota": 7.0
    },
    {
        "nome": "Danton",
        "matricula": 56789,
        "nota": 4.0
    },
    {
        "nome": "Nicolas",
        "matricula": 13567,
        "nota": 3.0
    }
]
```

## 🏗️ Arquitetura do Software

**O código foi construído aplicando o paradigma de Orientação a Objetos (POO), separando claramente as responsabilidades:**

* **Alunos (Entidade/Model):** Classe responsável por modelar os dados do estudante (Nome, Matrícula e Nota). Possui um método dedicado para_dicionario() que prepara os dados do objeto para a serialização.

* **GerenciadorAcademico (Controller):** Lida com as regras de negócio e operações de I/O (Input/Output). Gerencia a leitura inicial do arquivo JSON, a interação com o usuário via terminal e a gravação segura dos novos dados.
