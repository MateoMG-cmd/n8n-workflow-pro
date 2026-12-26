<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/portada-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/portada-light.svg">
    <img src="docs/portada-dark.svg" alt="Claude Skills: herramientas que le enseñan a Claude a hacer bien una tarea concreta" width="100%">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-0d0d11?style=flat-square&labelColor=26262e&color=2f8f55" alt="Licencia MIT"></a>
  <img src="https://img.shields.io/badge/python-3.8%2B-0d0d11?style=flat-square&labelColor=26262e&color=2f8f55" alt="Python 3.8 o más nuevo">
  <img src="https://img.shields.io/badge/dependencias-ninguna-0d0d11?style=flat-square&labelColor=26262e&color=2f8f55" alt="Sin dependencias">
</p>

<p align="center">
  <a href="#las-skills">Skills</a> ·
  <a href="#instalar">Instalar</a> ·
  <a href="#preguntas-frecuentes">Preguntas</a> ·
  <a href="#contribuir">Contribuir</a> ·
  <a href="#english">English</a>
</p>

Una skill es una carpeta con instrucciones y herramientas para una tarea. La instalas una vez y Claude la usa solo cuando tu pedido la necesita.

## Las skills

| Skill | Qué hace | Zip |
|---|---|---|
| **[n8n-workflow-pro](#n8n-workflow-pro)** | Crea, revisa y corrige flujos de n8n | [Descargar](https://github.com/MateoMG-cmd/claude-skills/raw/main/zips/n8n-workflow-pro.zip) |
| **[agentleak](#agentleak)** | Encuentra las claves que tus agentes de IA pueden leer | [Descargar](https://github.com/MateoMG-cmd/claude-skills/raw/main/zips/agentleak.zip) |

### n8n-workflow-pro

Describe lo que quieres automatizar y recibe un archivo `.json` listo para importar en n8n.

> «Cuando llegue un cliente nuevo, revisa que el correo sea válido, guárdalo en mi CRM y contesta si salió bien o mal.»

![Flujo de n8n que valida un cliente, lo guarda en el CRM y responde](skills/n8n-workflow-pro/docs/01-webhook.svg)

- **Completo:** nodos conectados, control de errores, reintentos y notas que explican cada parte.
- **Revisado:** un validador busca conexiones rotas, claves escritas y expresiones que no se van a evaluar.
- **Sin sorpresas:** los flujos se entregan apagados y las credenciales las conectas tú en n8n.

**[Ver ejemplos y documentación →](skills/n8n-workflow-pro)**

### agentleak

Revisa un proyecto y te dice qué claves quedan a la vista de Claude Code, Cursor, Gemini, Windsurf y Aider.

> «¿Mis claves están a salvo en este proyecto?»

![Salida de agentleak con varios hallazgos en un proyecto de prueba](docs/agentleak.svg)

- **Claro:** Claude explica cada hallazgo y cómo resolverlo.
- **Con tu permiso:** pregunta antes de agregar reglas de bloqueo a tu proyecto.
- **Privado:** el escáner no manda nada a internet y nunca muestra una clave completa.
- **También sin Claude:** en la terminal, antes de cada commit o en GitHub Actions.

**[Ver opciones y documentación →](skills/agentleak)**

## Instalar

### Claude

1. Descarga el zip de la skill desde [la tabla](#las-skills).
2. En Claude, abre **Ajustes → Capacidades** y comprueba que la ejecución de código esté activada.
3. En **Skills**, pulsa **Subir skill** y elige el zip.

### Claude Code

Instala las dos como plugin:

```text
/plugin marketplace add MateoMG-cmd/claude-skills
/plugin install claude-skills@mateomg
```

<details>
<summary><b>Instalar solo una</b></summary>

<br>

Copia su carpeta a `~/.claude/skills/` y abre una sesión nueva. Por ejemplo, en macOS o Linux:

```bash
git clone https://github.com/MateoMG-cmd/claude-skills.git
mkdir -p ~/.claude/skills
cp -r claude-skills/skills/agentleak ~/.claude/skills/
```

</details>

<details>
<summary><b>Usar agentleak sin Claude</b></summary>

<br>

```bash
pipx install "git+https://github.com/MateoMG-cmd/claude-skills#subdirectory=skills/agentleak"
agentleak
```

Para pre-commit y GitHub Actions, sigue [su documentación](skills/agentleak#usar).

</details>

## Preguntas frecuentes

<details>
<summary><b>¿Tengo que decirle a Claude que use la skill?</b></summary>

<br>

No. Claude la elige según lo que pides. Si quieres asegurarte, menciónala: «usa agentleak para revisar este proyecto».

</details>

<details>
<summary><b>¿Cuál me sirve en la app y cuál en Claude Code?</b></summary>

<br>

`n8n-workflow-pro` funciona bien en las dos. `agentleak` revisa carpetas de tu computadora, así que es más útil en Claude Code.

</details>

<details>
<summary><b>¿Cómo la actualizo?</b></summary>

<br>

En Claude, descarga el zip nuevo y vuelve a subirlo. Una skill instalada no cambia sola cuando se actualiza este repositorio.

</details>

<details>
<summary><b>Instalé agentleak desde su repositorio anterior, ¿qué hago?</b></summary>

<br>

Ese repositorio ya no existe. Reinstálalo con el comando de [Instalar](#instalar) y, si lo usas como Action, cambia la dirección a `MateoMG-cmd/claude-skills/skills/agentleak@v1.0.0`.

</details>

## Contribuir

¿Encontraste un error o tienes una idea? [Abre un issue](https://github.com/MateoMG-cmd/claude-skills/issues). Si vas a cambiar una skill:

```text
claude-skills/
├── skills/
│   ├── n8n-workflow-pro/   SKILL.md, guías, ejemplos y scripts
│   └── agentleak/          SKILL.md, escáner y pruebas
├── zips/                   lo que se sube a Claude
└── empaquetar.py           genera los zips
```

1. Edita su carpeta en `skills/`. `SKILL.md` tiene las instrucciones que sigue Claude.
2. Corre las pruebas: `python -m unittest discover -s skills/agentleak/tests`.
3. Actualiza los zips: `python empaquetar.py`.

Cada cambio se prueba en Windows, macOS y Linux.

## English

Two skills for Claude, documented in Spanish. **n8n-workflow-pro** turns a plain request into an importable n8n workflow, with error handling and a validator. **agentleak** finds API keys and `.env` files that AI coding agents can read, and helps you block them. Both work with requests in English or Spanish. To install them in Claude Code, run the two `/plugin` commands [above](#claude-code).

---

<p align="center">
  <a href="LICENSE">MIT</a> · Hecho por <a href="https://github.com/MateoMG-cmd">MateoMG</a> en <a href="https://weddell.lat">Weddell</a>
</p>
