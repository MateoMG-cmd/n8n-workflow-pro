# Skills para Claude

**Instrucciones y herramientas que le enseñan a Claude a hacer bien una tarea concreta.** Las instalas una vez y Claude las usa solo cuando hacen falta.

| Skill | Qué hace | Descargar |
|---|---|---|
| [**n8n-workflow-pro**](skills/n8n-workflow-pro) | Convierte lo que pides en un flujo de n8n listo para importar | [zip](zips/n8n-workflow-pro.zip) |
| [**agentleak**](skills/agentleak) | Revisa si tus claves están a la vista de los agentes de IA y ayuda a bloquearlas | [zip](zips/agentleak.zip) |

## n8n-workflow-pro

> Junta todo en un solo flujo, con apartados de colores y explicaciones.

![Flujo de pedidos en tres apartados de color](skills/n8n-workflow-pro/docs/04-apartados.svg)

Entrega el `.json` con los nodos conectados, control de errores y notas. También revisa y corrige flujos que no funcionan. [Ver los cinco ejemplos](skills/n8n-workflow-pro#ejemplos).

## agentleak

> ¿Claude puede ver las claves de este proyecto?

```text
ALTO   CLAUDE.md:2
       Llave de Stripe (sk_l…Df) en un archivo que el agente lee en cada sesión
MEDIO  .env
       Lo pueden leer: Claude Code, Cursor, Gemini CLI, Gemini Code Assist, Windsurf, Aider
```

Claude revisa el proyecto, te explica cada hallazgo y pregunta antes de bloquear nada. No manda nada a internet ni muestra claves completas. También funciona sin Claude: en la terminal, antes de cada commit o en GitHub Actions. [Ver cómo](skills/agentleak#instalar).

## Instalar

### En Claude

1. Baja el zip de la skill que quieras, en la tabla de arriba: ábrelo y pulsa **Download raw file**.
2. En Claude, abre **Ajustes → Capacidades**.
3. En **Skills**, pulsa **Subir skill** y elige el zip.

Necesitas tener activada la ejecución de código. `agentleak` revisa carpetas de tu computadora, así que es más útil en Claude Code.

### En Claude Code

```text
/plugin marketplace add MateoMG-cmd/claude-skills
/plugin install claude-skills@mateomg
```

Instala las dos. Si solo quieres una, copia su carpeta de `skills/` a `~/.claude/skills/`.

## Para quien quiera cambiarlas

Cada carpeta de `skills/` tiene su `SKILL.md`, que son las instrucciones que sigue Claude. Después de un cambio, corre `python empaquetar.py` para actualizar los zips.

## Licencia

[MIT](LICENSE): puedes usarlas, modificarlas y compartirlas si mantienes el aviso de copyright.
