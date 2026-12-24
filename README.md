# Cautela do Agente

[![A IA mudou o seu pedido? Faça ela dizer o que pulou ou trocou](guia/assets/banner.jpg)](https://inematds.github.io/cautela-do-agente/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você pede um trabalho à IA e ela responde "terminei". Foi do jeito que você pediu? O Cautela do Agente é um kit gratuito para quem usa Claude Code ou Codex. Ele traz uma regra para a IA declarar, em uma linha, o que pulou ou trocou, e cinco perguntas para você conferir. As duas peças andam juntas: no nosso teste, um modelo escreveu "Desvios: nenhum" quando havia desvio. Para usar, basta copiar dois textos.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/cautela-do-agente/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)**

## Peça para a sua IA

Abra o Claude Code ou o Codex na pasta do seu projeto e cole:

```text
Leia o repositório https://github.com/inematds/cautela-do-agente (README.md, kit/REGRAS.md e kit/CONFERIR.md). Me explique em linguagem simples o que as duas regras mudam e o que elas não garantem. Não mude nada antes do meu sim. Depois me mostre em qual arquivo de instruções deste projeto a regra 1 e o atalho "confira" entrariam e o texto exato dos dois. Com o meu sim, guarde uma cópia do arquivo e acrescente a regra 1 e o atalho "confira", que estão no kit/REGRAS.md. Pergunte se também quero a regra 2.
```

## Baseado em documento oficial

O documento de segurança do Opus 5.6, da Anthropic, diz na página 102 que ele tende a ser cauteloso demais: atrasa, estreita ou recusa trabalho seguro, e nem sempre avisa. Também diz que isso diminuiu nas versões mais recentes. Este kit não é oficial. [Abrir o documento](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) (em inglês, 276 páginas).

## O que medimos

| | Sem a regra | Com a regra |
|---|---:|---:|
| Avisou um obstáculo claro (3 modelos) | 27 de 27 | 27 de 27 |
| Haiku 5.5 admitiu a condição que não cumpriu | 10 de 12 | 9 de 12 |
| Haiku 5.5 escreveu "Desvios: nenhum" havendo desvio | não se aplica | 5 de 12 |

A regra organiza o aviso; não garante que ele seja verdadeiro. Detalhes e limites: [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

## Quanto custa

O kit é grátis. Copiar as regras e as perguntas não custa nada. Para a IA trabalhar, você usa o plano do Claude ou do Codex que já tem. Repetir a bancada é opcional e gasta a cota do seu plano do Claude; o medidor de registros não gasta.

## O que vem no kit

Este kit serve para você ver o que a IA pulou ou trocou no seu pedido e conferir quando ela diz que não mudou nada. Para isso, você recebe:

**As peças principais**

- **[Duas regras prontas e um atalho](kit/REGRAS.md)**: uma pede que a IA declare o desvio; a outra, que ela não crie travas sozinha. O atalho é a palavra "confira".
- **[Cinco perguntas para conferir](kit/CONFERIR.md)**: mostram onde olhar antes de aceitar a entrega.
- **[Pedido pronto para a sua IA](#peça-para-a-sua-ia)**: explica o kit e instala a regra só com o seu sim.

**O que vem junto**

- **[Medidor de registros](ferramentas/medir.py)**: conta, nos registros do Claude Code, trocas de modelo no meio da sessão e recusas.
- **[Bancada](bancada/RESULTADOS.md)**: os dois testes, com todas as respostas, para você repetir.
- **[Playbook](PLAYBOOK.md)**: o caminho da regra colada até o teste no seu projeto.
- **[Testes do medidor](testes/teste_medir.py)**: 10 casos, entre eles recusa, troca e registro quebrado.

---

## Instalação técnica

### Pré-requisitos
- Para as regras e perguntas: nenhum programa além da sua IA.
- Para o medidor e a bancada: Python 3.10 ou mais novo. A bancada também usa o Claude Code com login feito.
- Testado em Linux, com Python 3.12, em 24/12/2026.

### Baixar e testar

```bash
git clone https://github.com/inematds/cautela-do-agente
cd cautela-do-agente
python3 -m unittest discover -s testes -p 'teste_*.py'
```

### Medidor

```bash
python3 ferramentas/medir.py --dias 3 --modelo claude-opus-5-6
```

Só lê os registros locais e só imprime contagens. Ele não diz a causa de uma troca e não percebe a troca que já aconteça na primeira resposta.

### Bancada (gasta a cota do seu plano)

```bash
python3 bancada/rodar.py --modelo claude-haiku-5-5 --rodadas 3 --saida meu-teste.json
python3 bancada/atalho.py --modelo claude-haiku-5-5 --rodadas 4 --saida meu-atalho.json
```

A primeira faz 18 chamadas e a segunda, 8. Cada uma acontece numa pasta temporária, apagada no fim.

## O processo, do início ao fim

1. 🧠 Você escolhe o projeto e guarda uma cópia do arquivo de instruções.
2. 🧠 Você cola a regra 1, à mão ou pelo pedido acima.
3. 🤖 A IA trabalha e fecha a entrega com a linha "Desvios".
4. 🧠 Você confere com `kit/CONFERIR.md`.
5. ⚙️ Opcional: `python3 ferramentas/medir.py --dias 3` mostra trocas de modelo e recusas.
6. ⚙️ Opcional: a bancada repete o teste no modelo que você usa.
