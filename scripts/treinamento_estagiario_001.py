#!/usr/bin/env python3
"""
Treinamento Estágio - Git e GitHub
Sequência de atividades práticas focadas em Python para iniciantes
"""

import subprocess
import os
from datetime import datetime


class TreinamentoEstagio:
    def __init__(self):
        self.atividades = []
        self.carregar_atividades()
    
    def carregar_atividades(self):
        """Carrega todas as atividades do treinamento"""
        
        self.atividades = [
            {
                "numero": 1,
                "titulo": "Setup Inicial (Básico)",
                "descricao": "Configuração do ambiente Git e GitHub",
                "passos": [
                    "1. Criar uma conta no GitHub (se não tiver)",
                    "2. Configurar nome e email no Git local:",
                    "   git config --global user.name 'Seu Nome'",
                    "   git config --global user.email 'seu.email@example.com'",
                    "3. Criar um repositório novo chamado 'projeto-estagio-python' no GitHub",
                    "4. IMPORTANTE: Adicionar @geda-valentim como colaborador do repositório:",
                    "   - Settings > Collaborators > Add people > geda-valentim",
                    "5. Clonar o repositório localmente:",
                    "   git clone https://github.com/seu-usuario/projeto-estagio-python.git",
                    "6. Criar um arquivo README.md descrevendo o projeto:",
                    "   # Projeto Estágio Python",
                    "   Repositório para aprendizado de Git/GitHub com Python",
                    "7. Fazer o primeiro commit:",
                    "   git add README.md",
                    "   git commit -m 'Initial commit: adiciona README'",
                    "8. Fazer push para o GitHub:",
                    "   git push origin main"
                ],
                "objetivo": "Familiarizar-se com comandos básicos e fluxo inicial",
                "entregavel": "README.md no repositório + @geda-valentim como colaborador"
            },
            {
                "numero": 2,
                "titulo": "Fluxo Básico de Trabalho",
                "descricao": "Praticar o ciclo add, commit, push com Python",
                "passos": [
                    "1. Criar um arquivo Python simples (calculadora.py) com função básica:",
                    "   def somar(a, b):",
                    "       return a + b",
                    "2. Adicionar ao stage e commitar:",
                    "   git add calculadora.py",
                    "   git commit -m 'feat: adiciona função somar'",
                    "3. Fazer push:",
                    "   git push origin main",
                    "4. Fazer 3 modificações diferentes, cada uma com seu commit:",
                    "   - Adicionar função subtrair()",
                    "   - Adicionar função multiplicar()",
                    "   - Adicionar função dividir() com tratamento de divisão por zero",
                    "5. Cada modificação = um commit descritivo",
                    "6. Ver o histórico de commits:",
                    "   git log --oneline --graph"
                ],
                "objetivo": "Dominar o fluxo básico de versionamento",
                "entregavel": "calculadora.py com 4 funções e 4 commits distintos"
            },
            {
                "numero": 3,
                "titulo": "Trabalhando com Branches",
                "descricao": "Criar, trabalhar e fazer merge de branches",
                "passos": [
                    "1. Criar uma branch 'feature/validacao-entrada':",
                    "   git checkout -b feature/validacao-entrada",
                    "2. Criar arquivo validacao.py com função que valida se entrada é número",
                    "3. Commitar na branch:",
                    "   git add validacao.py",
                    "   git commit -m 'feat: adiciona validação de entrada numérica'",
                    "4. Voltar para main:",
                    "   git checkout main",
                    "5. Criar branch 'feature/menu-interativo':",
                    "   git checkout -b feature/menu-interativo",
                    "6. Criar arquivo menu.py com menu simples para escolher operações",
                    "7. Commitar na branch",
                    "8. Fazer merge das duas branches na main (uma de cada vez):",
                    "   git checkout main",
                    "   git merge feature/validacao-entrada",
                    "   git merge feature/menu-interativo",
                    "9. Push das mudanças:",
                    "   git push origin main"
                ],
                "objetivo": "Trabalhar com desenvolvimento paralelo usando branches",
                "entregavel": "validacao.py e menu.py integrados na main"
            },
            {
                "numero": 4,
                "titulo": "Simulando Colaboração",
                "descricao": "Fork, Pull Request e Code Review",
                "passos": [
                    "1. Fazer fork de um repositório criado por @geda-valentim",
                    "2. Clonar o fork localmente",
                    "3. Criar branch 'feature/minha-contribuicao'",
                    "4. Adicionar uma nova função ou melhorar código existente",
                    "5. Commitar e fazer push da branch para SEU fork",
                    "6. Abrir Pull Request para o repositório original do @geda-valentim",
                    "7. Aguardar revisão, correções solicitadas",
                    "8. Fazer as correções pedidas na mesma branch",
                    "9. Push das correções (atualiza o PR automaticamente)",
                    "10. Aguardar aprovação e merge"
                ],
                "objetivo": "Entender fluxo de colaboração real com PR e code review",
                "entregavel": "Pull Request aprovado e mergeado"
            },
            {
                "numero": 5,
                "titulo": "Resolvendo Conflitos",
                "descricao": "Aprender a resolver conflitos de merge",
                "passos": [
                    "1. @geda-valentim fará alterações no mesmo arquivo que você",
                    "2. Você tenta fazer pull:",
                    "   git pull origin main",
                    "3. CONFLITO! Git mostrará onde está o problema",
                    "4. Abrir o arquivo e resolver manualmente:",
                    "   - Remover marcadores <<<<<<, ======, >>>>>>",
                    "   - Escolher qual código manter ou combinar ambos",
                    "5. Adicionar arquivo resolvido:",
                    "   git add arquivo-com-conflito.py",
                    "6. Commitar a resolução:",
                    "   git commit -m 'fix: resolve conflito de merge'",
                    "7. Push da resolução:",
                    "   git push origin main"
                ],
                "objetivo": "Dominar resolução de conflitos - situação comum no dia a dia",
                "entregavel": "Conflito resolvido e código funcionando"
            },
            {
                "numero": 6,
                "titulo": "Desfazendo Alterações",
                "descricao": "Aprender a voltar atrás quando necessário",
                "passos": [
                    "1. Fazer uma alteração errada em um arquivo (ex: deletar uma função)",
                    "2. Antes de commitar, desfazer com:",
                    "   git restore calculadora.py",
                    "3. Fazer uma alteração e commitar algo errado:",
                    "   git add .",
                    "   git commit -m 'mudança errada'",
                    "4. Reverter o commit mantendo histórico:",
                    "   git revert HEAD",
                    "5. Em ambiente de teste, experimentar git reset:",
                    "   git reset --soft HEAD~1  (volta 1 commit, mantém alterações)",
                    "   git reset --hard HEAD~1  (CUIDADO: apaga tudo!)",
                    "6. Ver diferenças entre restore, revert e reset"
                ],
                "objetivo": "Saber corrigir erros de forma segura",
                "entregavel": "Compreensão prática de restore, revert e reset"
            },
            {
                "numero": 7,
                "titulo": "Projeto Mini Real - Sistema de Tarefas",
                "descricao": "Projeto completo com Issues, Branches e PRs",
                "passos": [
                    "1. Criar um mini projeto: sistema de lista de tarefas em Python",
                    "2. Criar Issues no GitHub para cada funcionalidade:",
                    "   - Issue #1: Criar classe Tarefa",
                    "   - Issue #2: Adicionar função de listar tarefas",
                    "   - Issue #3: Adicionar função de marcar como concluída",
                    "   - Issue #4: Salvar/carregar tarefas em arquivo JSON",
                    "3. Para cada Issue, criar uma branch:",
                    "   git checkout -b feature/issue-1-classe-tarefa",
                    "4. Desenvolver, commitar e fazer PR referenciando a Issue:",
                    "   'feat: implementa classe Tarefa (closes #1)'",
                    "5. @geda-valentim revisar cada PR",
                    "6. Fazer merge após aprovação",
                    "7. Usar GitHub Projects para organizar o kanban (To Do, In Progress, Done)",
                    "8. Ao final, ter um projeto funcional completo"
                ],
                "objetivo": "Simular fluxo de trabalho profissional completo",
                "entregavel": "Sistema de tarefas funcionando + Issues fechadas + histórico limpo"
            }
        ]
    
    def exibir_menu(self):
        """Exibe menu principal do treinamento"""
        print("\n" + "="*60)
        print("🐍 TREINAMENTO ESTÁGIO - GIT & GITHUB COM PYTHON")
        print("="*60)
        print("\nSequência de Atividades:")
        print()
        for atividade in self.atividades:
            print(f"[{atividade['numero']}] {atividade['titulo']}")
        print("\n[0] Sair")
        print("="*60)
    
    def exibir_atividade(self, numero):
        """Exibe detalhes de uma atividade específica"""
        atividade = None
        for a in self.atividades:
            if a['numero'] == numero:
                atividade = a
                break
        
        if not atividade:
            print("\n❌ Atividade não encontrada!")
            return
        
        print("\n" + "="*60)
        print(f"📚 ATIVIDADE {atividade['numero']}: {atividade['titulo']}")
        print("="*60)
        print(f"\n📝 Descrição: {atividade['descricao']}")
        print(f"\n🎯 Objetivo: {atividade['objetivo']}")
        print(f"\n✅ Entregável: {atividade['entregavel']}")
        print("\n📋 PASSOS A SEGUIR:")
        print("-" * 60)
        for passo in atividade['passos']:
            print(passo)
        print("="*60)
    
    def executar(self):
        """Executa o menu interativo do treinamento"""
        while True:
            self.exibir_menu()
            try:
                escolha = int(input("\n👉 Escolha uma atividade para ver detalhes (0 para sair): "))
                
                if escolha == 0:
                    print("\n👋 Bom treinamento! Qualquer dúvida, pergunte ao @geda-valentim\n")
                    break
                elif 1 <= escolha <= len(self.atividades):
                    self.exibir_atividade(escolha)
                    input("\n⏎ Pressione ENTER para voltar ao menu...")
                else:
                    print("\n❌ Opção inválida! Escolha entre 0 e 7.")
            except ValueError:
                print("\n❌ Por favor, digite um número válido!")
            except KeyboardInterrupt:
                print("\n\n👋 Treinamento interrompido. Até logo!")
                break


def main():
    """Função principal"""
    treinamento = TreinamentoEstagio()
    treinamento.executar()


if __name__ == "__main__":
    main()
