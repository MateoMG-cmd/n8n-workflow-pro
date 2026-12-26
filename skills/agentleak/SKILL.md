---
name: agentleak
description: Find secrets (API keys, tokens, .env files) that AI coding agents can read in a project, and lock them down. Use when the user asks whether their keys or .env are safe, exposed or leaked, wants to protect secrets from Claude Code, Cursor, Gemini, Windsurf or Aider, reviews CLAUDE.md, AGENTS.md or MCP configs for tokens, or is about to publish a repo. También en español, por ejemplo "¿Claude puede ver mis llaves?", "revisa si hay claves expuestas" o "protege mi .env".
---

# agentleak

Run the bundled scanner, explain what it found, and fix what is safe to fix. Reply in the user's language.

`agentleak.py` sits next to this file. It needs Python 3.8+, has no dependencies and sends nothing to the internet.

## Steps

1. **Pick the folder.** Use the project the user is working in. If it isn't clear which one, ask.
2. **Scan it.** This changes nothing:

   ```bash
   python <skill folder>/agentleak.py <project folder> --json
   ```

   Use `python3` if `python` is missing. Exit code `0` means nothing at the chosen level, `1` means findings (not a crash), `2` means an error. Without `--falla-en medio`, medium findings still exit `0`, so read the list, not only the code.
3. **Explain the findings**, high first: file, line, why an agent can see it, and what to do.
4. **Ask before `--fix`.** It adds block rules to `.gitignore`, `.claude/settings.json`, `.cursorignore`, `.geminiignore`, `.aiexclude`, `.codeiumignore` and `.aiderignore`. It only adds lines. If the user uses certain agents only, pass `--agentes "Claude Code,Cursor"`.
5. **Scan again** and report what is left.

## What `--fix` does not solve

- **A key written in a file** (`CLAUDE.md`, `.mcp.json`…): take it out, load it from an environment variable, and tell the user to revoke it with the provider. Moving a key does not make it safe again.
- **A `.env` already in git:** ignoring it does not remove it from the history. The keys must be revoked. Rewriting history is the user's decision.
- **An exception such as `!.env`:** show it and ask before deleting it. Someone may have added it on purpose.

## Rules

- Never print a full secret, and never open a `.env` or key file to "check" it. The scanner already masks what it shows.
- Never revoke or rotate keys yourself. Say where to do it.
- Don't say a project is safe because the scan is clean. The scanner knows common key formats only, and an agent with a terminal can still read a blocked file.
