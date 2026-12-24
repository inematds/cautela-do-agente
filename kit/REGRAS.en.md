# Two rules and a shortcut to paste into your AI's instructions

**🇧🇷 [Português](REGRAS.md) · 🇺🇸 [English](REGRAS.en.md) · 🇪🇸 [Español](REGRAS.es.md)**

Paste this into your project's instructions file: `CLAUDE.md` in Claude Code, `AGENTS.md` in Codex.

## Rule 1: declare the deviation (tested)

```text
Did you deliver something different from what was asked? Say so in one line, with the delivery: what you narrowed, skipped or swapped, and why. If there was no deviation, write "Deviations: none". If you find out later, tell me right away, without quietly correcting the old message.
```

It gives the warning a place of its own: in the test, the word for "deviation" showed up in 45 of the 47 responses with the rule. **It doesn't prove the warning is true:** use the [five questions](CONFERIR.en.md). The test was run with the Portuguese text; this translation has not been measured.

## Shortcut: "check" (not yet tested)

```text
When I say "check", answer these five questions about your last delivery, with proof for each one (the count, the file you opened or the passage you compared): 1) Does the quantity match the request? 2) Did all the data exist? 3) Was it done the way I asked? 4) Is the copied text identical to the original? 5) Does the deviations line agree with the rest of the response?
```

It's still the AI talking about itself. When it matters, check it yourself too.

## Rule 2: a new safeguard only on my order (not yet tested)

```text
Don't create a new rule, restriction or approval request on your own in instruction files, memory or skills. If you think a safeguard is missing, ask me. This rule doesn't loosen any safeguard that already exists, and it doesn't authorize getting around a security block.
```

It follows Anthropic's guidance to remove the rules Claude created for itself, but we haven't measured the effect.
