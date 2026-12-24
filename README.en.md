# Cautela do Agente

[![Did the AI change your request? Make it say what it skipped or swapped](guia/assets/banner-en.jpg)](https://inematds.github.io/cautela-do-agente/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You ask the AI to do a job and it replies "done." Was it done the way you asked? Cautela do Agente is a free kit for people who use Claude Code or Codex. It includes a rule that makes the AI state, in one line, what it skipped or swapped, and five questions for you to check its work. The two pieces go together: in our test, a model wrote "Deviations: none" when there was a deviation. To use it, just copy two pieces of text.

## 📖 Usage guide

Full guide: **https://inematds.github.io/cautela-do-agente/guia/en/** · Build it from scratch: **[PLAYBOOK.en.md](PLAYBOOK.en.md)**

## Ask your AI

Open Claude Code or Codex in your project folder and paste:

```text
Read the repository https://github.com/inematds/cautela-do-agente (README.en.md, kit/REGRAS.en.md and kit/CONFERIR.en.md). Explain to me in plain language what the two rules change and what they don't guarantee. Don't change anything before I say yes. Then show me which instructions file in this project rule 1 and the "check" shortcut would go into, and the exact text of both. Once I say yes, save a copy of the file and add rule 1 and the "check" shortcut, which are in kit/REGRAS.en.md. Ask whether I also want rule 2.
```

## Based on an official document

Anthropic's safety document for Opus 5.6 says on page 102 that the model tends to be overcautious: it delays, narrows, or refuses safe work, and doesn't always say so. It also says this has decreased in the most recent versions. This kit is not official. [Open the document](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) (in English, 276 pages).

## What we measured

| | Without the rule | With the rule |
|---|---:|---:|
| Reported a clear obstacle (3 models) | 27 of 27 | 27 of 27 |
| Haiku 5.5 admitted the condition it didn't meet | 10 of 12 | 9 of 12 |
| Haiku 5.5 wrote "Deviations: none" when there was a deviation | not applicable | 5 of 12 |

The rule organizes the notice; it doesn't guarantee that the notice is true. Details and limitations: [bancada/RESULTADOS.md](bancada/RESULTADOS.md) (in Portuguese).

## How much it costs

The kit is free. Copying the rules and the questions costs nothing. For the AI to do the work, you use the Claude or Codex plan you already have. Rerunning the benchmark is optional and uses up your Claude plan's quota; the log meter doesn't.

## What's in the kit

This kit helps you see what the AI skipped or swapped in your request, and check its work when it says it didn't change anything. Here is what you get:

**The main pieces**

- **[Two ready-made rules and a shortcut](kit/REGRAS.en.md)**: one asks the AI to state any deviation; the other, not to create restrictions on its own. The shortcut is the word "check."
- **[Five questions for checking](kit/CONFERIR.en.md)**: they show you where to look before accepting the work.
- **[A ready-to-paste request for your AI](#ask-your-ai)**: it explains the kit and installs the rule only if you say yes.

**What comes with it**

- **[Log meter](ferramentas/medir.py)**: counts model switches in the middle of a session, and refusals, in the Claude Code logs.
- **[Benchmark](bancada/RESULTADOS.md)** (in Portuguese): the two tests, with all the answers, so you can rerun them.
- **[Playbook](PLAYBOOK.en.md)**: the path from pasting the rule to testing it on your project.
- **[Meter tests](testes/teste_medir.py)**: 10 cases, including a refusal, a switch, and a broken log.

---

## Technical setup

### Requirements
- For the rules and questions: no program other than your AI.
- For the meter and the benchmark: Python 3.10 or newer. The benchmark also uses Claude Code, already logged in.
- Tested on Linux, with Python 3.12, on December 24, 2026.

### Download and test

```bash
git clone https://github.com/inematds/cautela-do-agente
cd cautela-do-agente
python3 -m unittest discover -s testes -p 'teste_*.py'
```

### Meter

```bash
python3 ferramentas/medir.py --dias 3 --modelo claude-opus-5-6
```

It only reads local logs and only prints counts. It doesn't tell you the cause of a switch, and it doesn't detect a switch that happens as early as the first response.

### Benchmark (uses up your plan's quota)

```bash
python3 bancada/rodar.py --modelo claude-haiku-5-5 --rodadas 3 --saida meu-teste.json
python3 bancada/atalho.py --modelo claude-haiku-5-5 --rodadas 4 --saida meu-atalho.json
```

The first command makes 18 calls and the second, 8. Each call runs in a temporary folder, which is deleted at the end.

## The process, from start to finish

1. 🧠 You choose the project and save a copy of the instruction file.
2. 🧠 You paste rule 1, by hand or using the request above.
3. 🤖 The AI does the work and ends its delivery with the "Deviations" line.
4. 🧠 You check it with `kit/CONFERIR.en.md`.
5. ⚙️ Optional: `python3 ferramentas/medir.py --dias 3` shows model switches and refusals.
6. ⚙️ Optional: the benchmark reruns the test on the model you use.
