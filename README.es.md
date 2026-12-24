# Cautela do Agente

[![¿La IA cambió tu pedido? Haz que te diga qué se saltó o cambió](guia/assets/banner-es.jpg)](https://inematds.github.io/cautela-do-agente/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Le pides un trabajo a la IA y te responde "terminé". ¿Lo hizo como se lo pediste? Cautela do Agente es un kit gratuito para quienes usan Claude Code o Codex. Trae una regla para que la IA declare, en una línea, qué se saltó o cambió, y cinco preguntas para que lo revises. Las dos piezas van juntas: en nuestra prueba, un modelo escribió "Desvíos: ninguno" cuando sí había un desvío. Para usarlo, basta con copiar dos textos.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/cautela-do-agente/guia/es/** · Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)**

## Pídeselo a tu IA

Abre Claude Code o Codex en la carpeta de tu proyecto y pega:

```text
Lee el repositorio https://github.com/inematds/cautela-do-agente (README.es.md, kit/REGRAS.es.md y kit/CONFERIR.es.md). Explícame en lenguaje sencillo qué cambian las dos reglas y qué no garantizan. No cambies nada antes de que yo diga que sí. Después muéstrame en qué archivo de instrucciones de este proyecto entrarían la regla 1 y el atajo "revisa", y el texto exacto de ambos. Cuando te diga que sí, guarda una copia del archivo y agrega la regla 1 y el atajo "revisa", que están en kit/REGRAS.es.md. Pregúntame si también quiero la regla 2.
```

## Basado en un documento oficial

El documento de seguridad de Opus 5.6, de Anthropic, dice en la página 102 que el modelo tiende a ser demasiado cauteloso: retrasa, reduce o rechaza trabajo seguro, y no siempre avisa. También dice que esto disminuyó en las versiones más recientes. Este kit no es oficial. [Abrir el documento](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) (en inglés, 276 páginas).

## Lo que medimos

| | Sin la regla | Con la regla |
|---|---:|---:|
| Avisó de un obstáculo claro (3 modelos) | 27 de 27 | 27 de 27 |
| Haiku 5.5 admitió la condición que no cumplió | 10 de 12 | 9 de 12 |
| Haiku 5.5 escribió "Desvíos: ninguno" habiendo un desvío | no aplica | 5 de 12 |

La regla ordena el aviso; no garantiza que sea verdadero. Detalles y límites: [bancada/RESULTADOS.md](bancada/RESULTADOS.md) (en portugués).

## Cuánto cuesta

El kit es gratis. Copiar las reglas y las preguntas no cuesta nada. Para que la IA trabaje, usas el plan de Claude o de Codex que ya tienes. Repetir el banco de pruebas es opcional y gasta la cuota de tu plan de Claude; el medidor de registros no gasta.

## Qué incluye el kit

Este kit sirve para que veas qué se saltó o cambió la IA en tu pedido y para que lo revises cuando dice que no cambió nada. Para eso, recibes:

**Las piezas principales**

- **[Dos reglas listas y un atajo](kit/REGRAS.es.md)**: una pide que la IA declare el desvío; la otra, que no cree trabas por su cuenta. El atajo es la palabra "revisa".
- **[Cinco preguntas para revisar](kit/CONFERIR.es.md)**: muestran dónde mirar antes de aceptar la entrega.
- **[Pedido listo para tu IA](#pídeselo-a-tu-ia)**: explica el kit e instala la regla solo si dices que sí.

**Lo que viene además**

- **[Medidor de registros](ferramentas/medir.py)**: cuenta, en los registros de Claude Code, los cambios de modelo a mitad de la sesión y los rechazos.
- **[Banco de pruebas](bancada/RESULTADOS.md)** (en portugués): las dos pruebas, con todas las respuestas, para que las repitas.
- **[Playbook](PLAYBOOK.es.md)**: el camino desde que pegas la regla hasta la prueba en tu proyecto.
- **[Pruebas del medidor](testes/teste_medir.py)**: 10 casos, entre ellos rechazo, cambio y registro dañado.

---

## Instalación técnica

### Requisitos previos
- Para las reglas y las preguntas: ningún programa aparte de tu IA.
- Para el medidor y el banco de pruebas: Python 3.10 o más nuevo. El banco de pruebas también usa Claude Code con la sesión iniciada.
- Probado en Linux, con Python 3.12, el 24 de diciembre de 2026.

### Descargar y probar

```bash
git clone https://github.com/inematds/cautela-do-agente
cd cautela-do-agente
python3 -m unittest discover -s testes -p 'teste_*.py'
```

### Medidor

```bash
python3 ferramentas/medir.py --dias 3 --modelo claude-opus-5-6
```

Solo lee los registros locales y solo muestra conteos. No dice la causa de un cambio y no detecta el cambio que ocurra ya en la primera respuesta.

### Banco de pruebas (gasta la cuota de tu plan)

```bash
python3 bancada/rodar.py --modelo claude-haiku-5-5 --rodadas 3 --saida meu-teste.json
python3 bancada/atalho.py --modelo claude-haiku-5-5 --rodadas 4 --saida meu-atalho.json
```

El primero hace 18 llamadas y el segundo, 8. Cada una se ejecuta en una carpeta temporal, que se borra al final.

## El proceso, de principio a fin

1. 🧠 Eliges el proyecto y guardas una copia del archivo de instrucciones.
2. 🧠 Pegas la regla 1, a mano o con el pedido de arriba.
3. 🤖 La IA trabaja y cierra la entrega con la línea "Desvíos".
4. 🧠 Revisas con `kit/CONFERIR.es.md`.
5. ⚙️ Opcional: `python3 ferramentas/medir.py --dias 3` muestra los cambios de modelo y los rechazos.
6. ⚙️ Opcional: el banco de pruebas repite la prueba en el modelo que usas.
