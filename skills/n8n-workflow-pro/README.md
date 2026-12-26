# n8n Workflow Pro

**Skill para Claude que convierte lo que pides en un flujo de n8n listo para importar.**

Escribes lo que quieres automatizar y recibes un archivo `.json` con los nodos ya conectados, control de errores y notas que explican cada parte. Funciona en español y en inglés.

![Flujo de pedidos en tres apartados de color](docs/04-apartados.svg)

*Dibujo hecho a partir del archivo que genera [`examples/04_single_canvas.py`](examples/04_single_canvas.py). En n8n verás los mismos nodos y notas, con el estilo propio de n8n.*

[Ejemplos](#ejemplos) · [Instalar](#instalar) · [Usar](#usar) · [Qué hay dentro](#qué-hay-dentro)

## Ejemplos

### 1. Un formulario que guarda clientes en tu CRM

> Cuando llegue un lead por webhook, revisa que el correo sea válido, guárdalo en mi CRM y contesta si salió bien o mal.

![Flujo de alta de leads](docs/01-webhook.svg)

- Limpia los datos y valida el correo antes de guardar.
- Contesta 200 si se guardó, 400 si el correo no es válido y 502 si el CRM falla.
- Reintenta tres veces si el CRM no responde.

Código: [`examples/01_webhook_api.py`](examples/01_webhook_api.py)

### 2. Una sincronización cada hora

> Cada hora trae los pedidos nuevos y mándalos al almacén. Si uno falla, que no se detengan los demás.

![Flujo de sincronización de pedidos](docs/02-programado.svg)

- Envía en lotes de 20 para respetar los límites de la API.
- Se salta los pedidos que tu tienda ya marca como enviados.
- Registra los que fallan y sigue con el resto.
- Incluye un segundo flujo que avisa cuando hay un error.

Código: [`examples/02_scheduled_etl.py`](examples/02_scheduled_etl.py)

### 3. Un agente de IA que atiende a clientes

> Haz un agente de soporte que recuerde la conversación y pueda consultar el estado de un pedido.

![Flujo del agente de soporte](docs/03-agente.svg)

- Conecta el modelo, la memoria y la herramienta que consulta pedidos.
- Devuelve siempre la respuesta con el mismo formato, fácil de usar en otra app.

Código: [`examples/03_ai_agent.py`](examples/03_ai_agent.py)

### 4. Todo en un solo flujo, con apartados de color

> Junta todo en un solo flujo, con apartados de colores y explicaciones, como los de los tutoriales.

Es la imagen del principio. Cada apartado dice qué hace, cuándo se activa y qué credencial necesita. Los colores se repiten por tema.

Código: [`examples/04_single_canvas.py`](examples/04_single_canvas.py)

### 5. Revisar un flujo que no funciona

> Este flujo no se publica, ¿qué tiene?

Claude revisa el archivo con el validador incluido. Esta es su salida real con un flujo roto a propósito:

```text
ERROR:   2 webhooks share POST /pedidos: n8n refuses to publish the workflow
ERROR:   connections: 'Recibir pago' -> 'Avisar al cliente' targets a node that doesn't exist
WARNING: node 'Avisar' .body: contains '{{ }}' but doesn't start with '=' (won't evaluate)
WARNING: nodes 'Recibir pago' and 'Avisar' overlap on the canvas
WARNING: calls external services but has no retry/onError and no errorWorkflow set; mention the Error Workflow setting to the user

3 nodes, 2 connections, 2 errors, 3 warnings
```

En español: dos webhooks usan la misma dirección, una conexión apunta a un nodo que no existe, una expresión no se va a evaluar, hay dos nodos encimados y falta decidir qué pasa si la API no contesta.

### Más cosas que puedes pedir

- «Cuando llegue un formulario, guárdalo en Google Sheets y avísame por Telegram.»
- «Explícame qué hace este flujo», y pegas el JSON.
- «Pásame esta automatización de Zapier a n8n.»
- «Cambia este flujo que ya está en uso sin que deje de funcionar.»

## Qué cuida por ti

- **Credenciales:** van por referencia. El validador avisa si detecta una clave escrita en el archivo.
- **Errores:** reintentos en lo que depende de la red y un aviso cuando algo falla.
- **Duplicados:** tiene en cuenta que un flujo puede repetirse, para no cobrar ni enviar dos veces.
- **Orden:** nombres claros, notas explicativas y nodos acomodados de izquierda a derecha.

Los flujos se entregan **apagados**. Pruébalos con tus datos antes de publicarlos.

## Instalar

### En Claude

1. En esta página, pulsa **Code → Download ZIP**.
2. En Claude, abre **Ajustes → Capacidades**.
3. En **Skills**, pulsa **Subir skill** y elige el zip.
4. Comprueba que **n8n-workflow-pro** queda encendida.

Necesitas tener activada la ejecución de código. Si no ves la sección de Skills, revisa esa opción en la misma pantalla.

### En Claude Code

```bash
git clone https://github.com/MateoMG-cmd/n8n-workflow-pro.git ~/.claude/skills/n8n-workflow-pro
```

Después abre una sesión nueva.

## Usar

1. Pídele a Claude el flujo con tus palabras.
2. En n8n, abre **Workflows → ⋯ → Import from file** y elige el `.json`.
3. Conecta tus credenciales en los nodos que las piden y cambia los textos `REEMPLAZAR_…`.
4. Pulsa **Execute workflow** para probarlo y publícalo cuando funcione.

## Qué hay dentro

| Carpeta o archivo | Para qué sirve |
|---|---|
| `SKILL.md` | Las instrucciones que sigue Claude |
| `references/` | Guías de nodos, expresiones, agentes de IA, errores, lienzo por apartados y publicación |
| `scripts/n8n_builder.py` | Constructor de flujos en Python |
| `scripts/validate_workflow.py` | Validador de flujos |
| `scripts/deploy_workflow.py` | Sube un flujo a tu n8n por su API (variables `N8N_URL` y `N8N_API_KEY`) |
| `examples/` | Los cuatro ejemplos de esta página |
| `docs/` | Los dibujos de esta página y el script que los genera |

### Usar los scripts sin Claude

Solo necesitas Python 3:

```bash
python examples/01_webhook_api.py lead.json
python scripts/validate_workflow.py lead.json
```

## Licencia

[MIT](LICENSE): puedes usarla, modificarla y compartirla si mantienes el aviso de copyright.
