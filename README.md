# 🎓 Treinamento de Estágio - CGU

## 📋 Sobre o Projeto

Este repositório contém o material e as atividades práticas do **Plano de Desenvolvimento do Estagiário de Tecnologia da CGU**. O programa foi estruturado para desenvolver competências essenciais em desenvolvimento de software, automação e tratamento de dados, com foco em segurança e eficiência no setor público.

**Carga Horária:** 6 horas diárias  
**Supervisor:** @geda-valentim

---

## 🎯 Objetivo

Ao final do estágio, o profissional estará apto a contribuir ativamente no desenvolvimento de software, automação de rotinas e tratamento de dados, aplicando as melhores práticas de engenharia de software e segurança da informação.

---

## 📚 Estrutura do Treinamento

O aprendizado está organizado em **4 fases progressivas**, cada uma focada em aspectos fundamentais do desenvolvimento:

### 🔹 Fase I: Base e Infraestrutura (Semanas 1-3)
**Objetivo:** Dominar o ambiente de trabalho e ferramentas essenciais

- **Linux (Comandos Shell)**
  - Estrutura de diretórios e manipulação de arquivos
  - Permissões (chmod) e navegação
  - Utilitários: grep, awk
  - *Entregável:* Script de backup em Shell

- **Git/GitHub**
  - Conceitos: commit, branch, merge, pull, push
  - Resolução de conflitos
  - Fluxo de trabalho com Pull Requests
  - *Entregável:* Primeiro PR em repositório de treinamento

- **Python**
  - Sintaxe básica e estruturas de dados
  - Orientação a objetos
  - Bibliotecas para manipulação de dados (Pandas)
  - *Entregável:* Script para processar CSV de dados de auditoria

- **Inglês Técnico**
  - Leitura de documentação oficial
  - Vocabulário essencial de desenvolvimento
  - *Prática diária:* 30 minutos de leitura técnica

### 🔹 Fase II: Lógica e Dados (Semanas 4-6)
**Objetivo:** Desenvolver capacidade de resolver problemas e manipular dados

- **React (Frontend)**
  - Componentes funcionais, Props, State
  - Hooks: useState, useEffect
  - Consumo de APIs
  - *Entregável:* Componente React interativo (lista de tarefas)

- **SQL Server (T-SQL)**
  - Modelagem de dados
  - Comandos CRUD (Select, Insert, Update, Delete)
  - Joins, Índices e otimização de queries
  - *Entregável:* Queries complexas em banco de teste

- **LeetCode (Algoritmos)**
  - Estruturas de dados: listas, pilhas, filas
  - Análise de complexidade (Big O)
  - *Prática diária:* 1h resolvendo 1-2 problemas

### 🔹 Fase III: Engenharia de Software (Semanas 7-9)
**Objetivo:** Entender como código é construído, testado e entregue

- **Data Pipelines (ETL)**
  - Conceitos de Extração, Transformação e Carga
  - Fluxos de automação de dados
  - *Entregável:* Pipeline usando n8n ou Airflow

- **CI/CD (Integração Contínua)**
  - Automação de testes e deployment
  - GitHub Actions
  - *Entregável:* Workflow de CI/CD para testes automáticos

### 🔹 Fase IV: Qualidade e Segurança (Semanas 10-12)
**Objetivo:** Garantir robustez e proteção das aplicações

- **Cyber Security (Fundamentos)**
  - OWASP Top 10: SQL Injection, XSS
  - Criptografia e proteção de dados
  - *Entregável:* Análise e correção de vulnerabilidades

- **Projeto Integrado**
  - Sistema full-stack (React + Python/Django + SQL)
  - Simulação de registro de processo de auditoria
  - Aplicação de CI/CD e segurança
  - *Entregável:* Projeto completo documentado

---

## ⏱️ Estrutura Diária (6 horas)

| Bloco | Duração | Atividade |
|-------|---------|-----------|
| 📖 Estudo/Teoria | 2h | Cursos, documentação, tutoriais |
| 💻 Prática Aplicada | 2h 30min | Codificação e trabalho em tarefas reais |
| 🧩 Resolução de Lógica | 1h | LeetCode, desafios de programação |
| 📚 Imersão em Docs | 30min | Leitura de documentação em Inglês |

---

## 🚀 Como Usar Este Repositório

### 1. Configuração Inicial

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/projeto-estagio-python.git
cd projeto-estagio-python

# Configure o Git
git config --global user.name "Seu Nome"
git config --global user.email "seu.email@example.com"

# Adicione o supervisor como colaborador
# Settings > Collaborators > Add people > @geda-valentim
```

### 2. Execute o Script de Treinamento

```bash
# Execute o script interativo
python3 treinamento_estagio.py
```

O script apresentará um menu com 7 atividades práticas progressivas focadas em Python e Git.

### 3. Organização de Pastas

```
projeto-estagio-python/
│
├── README.md                    # Este arquivo
├── treinamento_estagio.py       # Script interativo de atividades
│
├── fase1-base/                  # Fase I: Base e Infraestrutura
│   ├── shell-scripts/
│   ├── python-basico/
│   └── git-exercises/
│
├── fase2-dados/                 # Fase II: Lógica e Dados
│   ├── react-components/
│   ├── sql-queries/
│   └── leetcode-solutions/
│
├── fase3-engenharia/            # Fase III: Engenharia de Software
│   ├── data-pipelines/
│   └── ci-cd-workflows/
│
└── fase4-projeto-final/         # Fase IV: Projeto Integrado
    ├── frontend/
    ├── backend/
    └── database/
```

---

## 📝 Atividades Práticas de Git/GitHub

Este repositório inclui 7 atividades práticas progressivas:

1. **Setup Inicial** - Configuração do ambiente Git e GitHub
2. **Fluxo Básico** - Praticar add, commit, push
3. **Trabalhando com Branches** - Desenvolvimento paralelo
4. **Simulando Colaboração** - Fork e Pull Requests
5. **Resolvendo Conflitos** - Merge conflicts
6. **Desfazendo Alterações** - restore, revert, reset
7. **Projeto Mini Real** - Sistema de tarefas completo

Execute `python3 treinamento_estagio.py` para ver os detalhes de cada atividade.

---

## 📖 Recursos de Aprendizado

### 🇬🇧 Inglês Técnico
- [VOA Learning English](https://learningenglish.voanews.com/p/5644.html)
- [Many Things - VOA Lessons](https://www.manythings.org/voa/lessons/)
- **Meta:** 30 minutos diários de leitura técnica

### 🐍 Python
- [Curso em Vídeo - Python (Guanabara)](https://www.youtube.com/watch?v=S9uPNppGsGo)
- Documentação oficial: [python.org](https://docs.python.org/3/)
- Biblioteca Pandas para análise de dados

### 🔀 Git/GitHub
- [Curso Git/GitHub - Gustavo Guanabara](https://youtu.be/192HgwRgOYE)
- [Pro Git Book (gratuito)](https://git-scm.com/book/pt-br/v2)
- Documentação GitHub: [docs.github.com](https://docs.github.com)

### 🧩 LeetCode & Algoritmos
- [LeetCode](https://leetcode.com/) - Resolução diária de problemas
- Foco inicial: problemas de nível "Easy"
- Objetivo: 1-2 problemas por dia (1h)

---

## 📊 Acompanhamento de Progresso

### ✅ Checklist Fase I (Semanas 1-3)

- [ ] Configurar ambiente Linux (WSL)
- [ ] Criar script de backup em Shell
- [ ] Completar Lessons 1-10 de Inglês
- [ ] Enviar primeiro Pull Request
- [ ] Desenvolver script Python para processar CSV
- [ ] Assistir Cursos Python #1-5

### ✅ Checklist Fase II (Semanas 4-6)

- [ ] Criar componente React interativo
- [ ] Escrever 10 queries SQL complexas
- [ ] Resolver 30 problemas LeetCode (Easy)
- [ ] Completar Lessons 11-25 de Inglês

### ✅ Checklist Fase III (Semanas 7-9)

- [ ] Mapear fluxo de dados de sistema CGU
- [ ] Criar pipeline ETL funcional
- [ ] Configurar workflow CI/CD com testes
- [ ] Completar Lessons 26-40 de Inglês

### ✅ Checklist Fase IV (Semanas 10-12)

- [ ] Identificar e corrigir vulnerabilidades OWASP
- [ ] Desenvolver projeto integrado full-stack
- [ ] Documentar código completo
- [ ] Completar Lessons 41-52 de Inglês
- [ ] Apresentar projeto final

---

## 🤝 Contribuindo

Este é um repositório de aprendizado. Para contribuir:

1. Crie uma branch para sua funcionalidade
   ```bash
   git checkout -b feature/minha-contribuicao
   ```

2. Faça commit das suas alterações
   ```bash
   git add .
   git commit -m "feat: adiciona nova funcionalidade"
   ```

3. Faça push da branch
   ```bash
   git push origin feature/minha-contribuicao
   ```

4. Abra um Pull Request para revisão do @geda-valentim

---

## 🎓 Padrões de Commit

Seguimos o padrão de commits semânticos:

- `feat:` - Nova funcionalidade
- `fix:` - Correção de bug
- `docs:` - Documentação
- `style:` - Formatação de código
- `refactor:` - Refatoração
- `test:` - Testes
- `chore:` - Manutenção

Exemplo:
```bash
git commit -m "feat: adiciona função de validação de entrada"
```

---

## 📞 Contato e Suporte

**Supervisor:** @geda-valentim  
**Organização:** CGU (Controladoria-Geral da União)

Para dúvidas ou revisões:
1. Abra uma Issue neste repositório
2. Solicite revisão em Pull Requests
3. Entre em contato direto com o supervisor

---

## 📄 Licença

Este material é de uso interno para fins educacionais no programa de estágio da CGU.

---

## 🌟 Dicas de Sucesso

1. **Consistência é chave**: Mantenha a rotina diária de 6 horas
2. **Documente tudo**: Anote aprendizados e dificuldades
3. **Peça ajuda**: Não hesite em tirar dúvidas
4. **Pratique diariamente**: Especialmente LeetCode e Inglês
5. **Revise código**: Sempre faça code review antes de PR
6. **Teste antes de commitar**: Garanta que o código funciona

---

**Última atualização:** Outubro/2025  
**Versão:** 1.0

Bons estudos! 🚀
