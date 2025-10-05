# 🏦 Sistema Bancário Avançado em Python

Projeto desenvolvido como parte do **Bootcamp Suzano – Python Developer #2** da **Digital Innovation One (DIO)**.  
O objetivo deste projeto foi aprimorar o sistema bancário anterior, aplicando conceitos mais avançados de **programação estruturada**, **organização de funções**, **parâmetros especiais** e **estrutura de dados**.

Este sistema simula operações bancárias reais, incluindo **cadastro de usuários**, **criação de contas**, **depósitos**, **saques**, **extratos** e **listagem de contas**, tudo via terminal.

---

## 🧠 Sobre o Projeto

O **Sistema Bancário Avançado em Python** amplia as funcionalidades do sistema inicial, permitindo que múltiplos usuários e contas sejam gerenciados simultaneamente.

Com foco em **boas práticas de código e modularização**, o sistema utiliza funções independentes e validações detalhadas para garantir segurança e clareza nas operações.

### Operações disponíveis:

- 💵 **Depósitos**
- 💸 **Saques**
- 📄 **Exibição de Extrato**
- 👤 **Criação de Usuário**
- 🏧 **Criação de Conta**
- 🗂️ **Listagem de Contas**
- 🚪 **Saída do Sistema**

---

## ⚙️ Funcionalidades

| Função | Descrição |
|--------|------------|
| **[d] Depositar** | Adiciona valores positivos ao saldo de uma conta existente. |
| **[s] Sacar** | Permite até **3 saques diários** por conta, com limite de **R$ 500,00 por operação**. |
| **[e] Extrato** | Mostra o histórico completo de transações e o saldo atual. |
| **[nu] Novo Usuário** | Cadastra um novo cliente informando CPF, nome, data de nascimento e endereço. |
| **[nc] Nova Conta** | Cria uma conta vinculada a um usuário já cadastrado. |
| **[lc] Listar Contas** | Exibe todas as contas registradas com agência, número e titular. |
| **[q] Sair** | Encerra o programa de forma segura. |

💡 **Validações Implementadas:**
- Impede saques acima do saldo ou do limite.  
- Bloqueia saques com valor inválido (zero ou negativo).  
- Garante unicidade de CPF para cada usuário.  
- Impede criação de conta sem um usuário associado.

---

## 🧩 Conceitos Aplicados

Durante o desenvolvimento, foram explorados conceitos fundamentais e intermediários da linguagem Python, como:

- **Funções com parâmetros posicionais e nomeados (`/` e `*`)**  
- **Estrutura de dados com listas e dicionários**  
- **Laços de repetição e condicionais compostas**  
- **Boas práticas de modularização de código**  
- **Validação e filtragem de dados de entrada**  
- **Uso de `textwrap.dedent()` para menus formatados**

---

## 📚 Tecnologias Utilizadas

- 🐍 **Python 3.x**
- 💬 **Entrada e saída via terminal**
- 🧠 **Lógica de Programação Estruturada**
- ⚙️ **Funções e Estruturas de Controle**

---

## 🧠 Aprendizados

> “Código limpo é aquele que expressa claramente o que foi pensado.”

Durante o desenvolvimento deste projeto, foram consolidados aprendizados sobre:
- Estruturar sistemas modulares e reutilizáveis.  
- Implementar validações seguras e organizadas.  
- Trabalhar com funções de forma profissional.  
- Simular comportamentos de sistemas bancários reais.  

---

## 🏅 Bootcamp

**Bootcamp:** 🧩 *Suzano – Python Developer #2*  
**Plataforma:** [Digital Innovation One (DIO)](https://web.dio.me)  
**Propósito:** Capacitar novos desenvolvedores Python para o mercado, com foco em resolução de problemas práticos e construção de portfólio técnico.

---

## 👨‍💻 Autor

**Desenvolvido por:** Mr Marius  
💼 **GitHub:** [github.com/mr-marius](https://github.com/mr-marius)  
🎓 **Bootcamp:** Suzano – Python Developer #2 (DIO)

---

## 🪪 Licença

Este projeto está sob a **Licença MIT** — sinta-se livre para usar, modificar e compartilhar.

---

## 🌟 Inspiração

> _“Grandes sistemas nascem quando unimos lógica, clareza e propósito.”_  
> — Bootcamp Suzano – Python Developer #2
