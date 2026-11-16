# n8n Workflow Pro · skill para Claude

Pídele a Claude un flujo de n8n en tus palabras y te lo entrega como **JSON listo para importar**: nodos con nombres claros, control de errores y credenciales por referencia (nunca escritas en el archivo).

Funciona en español y en inglés.

## Qué hace

- **Diseña antes de escribir:** saca el disparador, los pasos y las salidas de tu petición, y te dice qué ha supuesto.
- **Genera el JSON con un constructor propio** (`scripts/n8n_builder.py`), que crea ids únicos, conexiones correctas y expresiones con el formato de n8n.
- **Lo valida antes de dártelo** (`scripts/validate_workflow.py`): conexiones rotas, nodos sueltos, expresiones mal escritas, claves pegadas en el flujo o falta de control de errores.
- **Lo hace resistente:** reintentos en los nodos que dependen de la red, flujo de errores y protección contra duplicados.
- **También arregla, revisa y explica** flujos que ya tengas.

## Instalarla en Claude

1. Arriba en esta página, pulsa **Code → Download ZIP**.
2. En Claude, abre **Ajustes → Capacidades**.
3. En **Skills**, pulsa **Subir skill** y elige el zip que descargaste.
4. Comprueba que el interruptor de **n8n-workflow-pro** queda encendido.

Las skills necesitan que tengas activada la ejecución de código en Claude. Si no ves la sección de Skills, revisa esa opción en la misma pantalla.

### En Claude Code

Copia esta carpeta en tu carpeta de skills (`~/.claude/skills/n8n-workflow-pro/`) y abre una sesión nueva.

## Usarla

Escríbele a Claude lo que quieres automatizar, por ejemplo:

> Cuando llegue un formulario, guárdalo en Google Sheets y avísame por Telegram.

Claude te devuelve el archivo `.json` y un resumen con lo que hace el flujo, las credenciales que tienes que crear y cómo probarlo.

### Importarlo en n8n

1. En n8n, abre **Workflows → ⋯ → Import from file** y elige el `.json` (o pega su contenido en el lienzo).
2. Conecta tus credenciales en los nodos que las piden (Google Sheets, Telegram…).
3. Pulsa **Execute workflow** para probarlo.

## Qué hay dentro

| Carpeta o archivo | Para qué sirve |
|---|---|
| `SKILL.md` | Las instrucciones que sigue Claude |
| `references/` | Guías de formato JSON, nodos, expresiones, agentes de IA, errores y despliegue |
| `scripts/n8n_builder.py` | Constructor de flujos en Python |
| `scripts/validate_workflow.py` | Validador de flujos: `python scripts/validate_workflow.py flujo.json` |
| `scripts/deploy_workflow.py` | Sube un flujo a tu n8n por su API (usa las variables `N8N_URL` y `N8N_API_KEY`) |
| `examples/` | Tres ejemplos completos: webhook a API, ETL programado y agente de IA |

## Requisitos de los scripts

Python 3, sin dependencias externas. Para probar un ejemplo:

```bash
python examples/01_webhook_api.py
python scripts/validate_workflow.py 01_webhook_api.json
```

## Licencia

MIT: puedes usarla, modificarla y compartirla libremente, siempre que mantengas el aviso de copyright. Detalles en [LICENSE](LICENSE).
