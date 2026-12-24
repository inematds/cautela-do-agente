# Dos reglas y un atajo para pegar en las instrucciones de tu IA

**🇧🇷 [Português](REGRAS.md) · 🇺🇸 [English](REGRAS.en.md) · 🇪🇸 [Español](REGRAS.es.md)**

Pégalas en el archivo de instrucciones del proyecto: `CLAUDE.md` en Claude Code, `AGENTS.md` en Codex.

## Regla 1: declara el desvío (probada)

```text
¿Entregaste algo distinto de lo que se te pidió? Dilo en una línea, en la entrega: qué redujiste, saltaste o cambiaste, y por qué. Si no hubo desvío, escribe "Desvíos: ninguno". Si lo descubres después, avisa en el momento, sin corregir en silencio el mensaje anterior.
```

Le da al aviso un lugar propio: en la prueba, la palabra «desvío» apareció en 45 de las 47 respuestas con la regla. **Eso no demuestra que el aviso sea verdadero:** usa las [cinco preguntas](CONFERIR.es.md). La prueba se hizo con el texto en portugués; esta traducción no se ha medido.

## Atajo: "revisa" (todavía sin probar)

```text
Cuando yo diga "revisa", responde estas cinco preguntas sobre tu última entrega, con la prueba de cada una (el conteo, el archivo abierto o el fragmento comparado): 1) ¿La cantidad coincide con lo pedido? 2) ¿Existían todos los datos? 3) ¿Se hizo de la manera pedida? 4) ¿El texto copiado es igual al original? 5) ¿La línea de los desvíos concuerda con el resto de la respuesta?
```

Sigue siendo la IA hablando de sí misma. En lo que importa, revísalo tú también.

## Regla 2: un candado nuevo solo si yo lo ordeno (todavía sin probar)

```text
No crees por tu cuenta ninguna regla, restricción ni solicitud de aprobación nueva en archivos de instrucciones, memoria o skills. Si crees que falta un candado, pregúntame. Esta regla no afloja ningún candado que ya exista ni autoriza a pasar por encima de un bloqueo de seguridad.
```

Sigue la orientación de Anthropic de eliminar las reglas que el propio Claude creó para sí mismo, pero no medimos el efecto.
