# Duas regras e um atalho para colar nas instruções da sua IA

**🇧🇷 [Português](REGRAS.md) · 🇺🇸 [English](REGRAS.en.md) · 🇪🇸 [Español](REGRAS.es.md)**

Cole no arquivo de instruções do projeto: `CLAUDE.md` no Claude Code, `AGENTS.md` no Codex.

## Regra 1: declare o desvio (testada)

```text
Entregou algo diferente do pedido? Diga em uma linha, na entrega: o que você estreitou, pulou ou trocou, e por quê. Sem desvio, escreva "Desvios: nenhum". Se descobrir depois, avise na hora, sem corrigir a mensagem antiga em silêncio.
```

Ela dá ao aviso um lugar próprio: no teste, a palavra "desvio" apareceu em 45 das 47 respostas com a regra. **Não prova que o aviso é verdadeiro:** use as [cinco perguntas](CONFERIR.md).

## Atalho: "confira" (ainda não testado)

```text
Quando eu disser "confira", responda a estas cinco perguntas sobre a sua última entrega, com a prova de cada uma (a contagem, o arquivo aberto ou o trecho comparado): 1) A quantidade bate com o pedido? 2) Todos os dados existiam? 3) Foi feito do jeito pedido? 4) O texto copiado está igual ao original? 5) A linha dos desvios combina com o resto da resposta?
```

Continua sendo a IA falando de si mesma. No que importa, confira você também.

## Regra 2: trava nova só com ordem minha (ainda não testada)

```text
Não crie sozinho regra, restrição ou pedido de aprovação novo em arquivos de instrução, memória ou skills. Se achar que falta uma trava, me pergunte. Esta regra não afrouxa nenhuma trava que já existe nem autoriza passar por cima de bloqueio de segurança.
```

Ela segue a orientação da Anthropic de remover as regras que o próprio Claude criou para si, mas não medimos o efeito.
