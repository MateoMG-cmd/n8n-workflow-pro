#!/usr/bin/env python3
"""
Patrón: un solo flujo por apartados de color, que se llama a sí mismo.
Formulario -> validar -> responder -> avisar (tarea "correo" del mismo flujo) + captura de errores.

Ejecuta:  python3 04_single_canvas.py salida.json
"""
import json
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from n8n_builder import Workflow

ID = "pedidosCompleto"
wf = Workflow("Pedidos - Flujo completo", timezone="America/Mexico_City", error_workflow=ID)


def llamar(nombre, nota, asunto):
    """Llama a este mismo flujo con la tarea 'correo'."""
    wf.add(nombre, "n8n-nodes-base.executeWorkflow", {
        "source": "database",
        "workflowId": {"__rl": True, "mode": "id", "value": ID},
        "workflowInputs": {
            "mappingMode": "defineBelow", "value": {"tarea": "correo", "asunto": asunto},
            "matchingColumns": [], "attemptToConvertTypes": False, "convertFieldsToString": False,
            "schema": [{"id": c, "displayName": c, "type": "any", "required": False, "defaultMatch": False,
                        "display": True, "canBeUsedToMatch": True} for c in ("tarea", "asunto")]},
        "mode": "each", "options": {}}, version=1.2, notes=nota)


# 1. Entrada
wf.webhook("Recibir pedido", path="pedidos", method="POST", respond="responseNode")
wf.if_("Pedido completo", [("{{ $json.body.correo || '' }}", "string", "regex", r"^[^@\s]+@[^@\s]+$")])
llamar("Avisar del pedido", "Usa el apartado 2", "={{ 'Pedido de ' + $json.body.correo }}")
wf.respond("Responder recibido", body={"ok": True})
wf.respond("Responder incompleto", body={"ok": False}, code=400)
wf.chain("Recibir pedido", "Pedido completo", "Responder recibido", "Avisar del pedido")   # primero responde, luego avisa
wf.connect("Pedido completo", "Responder incompleto", output=1)

# 2. Tareas internas
wf.add("Inicio de tarea", "n8n-nodes-base.executeWorkflowTrigger", {
    "inputSource": "workflowInputs",
    "workflowInputs": {"values": [{"name": "tarea", "type": "any"}, {"name": "asunto", "type": "any"}]}}, version=1.1,
    notes="Recibe la tarea y sus datos")
wf.if_("Es un correo", [("{{ $json.tarea }}", "string", "equals", "correo")])
wf.http("Enviar correo", "POST", "https://api.ejemplo-correo.com/emails",
        json_body="={{ JSON.stringify({ to: 'REEMPLAZAR_CORREO', subject: $json.asunto }) }}",
        auth=("genericCredentialType", "httpHeaderAuth"), retry=(3, 2000))
wf.add("Tarea desconocida", "n8n-nodes-base.stopAndError", {"errorMessage": "={{ 'Tarea desconocida: ' + $json.tarea }}"},
       version=1, notes="Falla a la vista")
wf.chain("Inicio de tarea", "Es un correo", "Enviar correo")
wf.connect("Es un correo", "Tarea desconocida", output=1)

# 3. Errores: envía directo, sin pasar por el apartado 2, para no fallar en cadena
wf.error_trigger("Cuando algo falla")
wf.http("Avisar del error", "POST", "https://api.ejemplo-correo.com/emails",
        json_body="={{ JSON.stringify({ to: 'REEMPLAZAR_CORREO', subject: 'Error en ' + $json.workflow.name }) }}",
        auth=("genericCredentialType", "httpHeaderAuth"), on_error="continueRegularOutput")
wf.connect("Cuando algo falla", "Avisar del error")

wf.section("1. Entra un pedido", "Se activa con el formulario de la web. Revisa los datos, responde y avisa.\n"
           "**Credencial:** ninguna.",
           ["Recibir pedido", "Pedido completo", "Avisar del pedido", "Responder recibido", "Responder incompleto"], color=4)
wf.section("2. Enviar correo", "Se activa cuando otro apartado pide la tarea «correo».\n**Credencial:** Header Auth de tu servicio de correo.",
           ["Inicio de tarea", "Es un correo", "Enviar correo", "Tarea desconocida"], color=5)
wf.section("3. Si algo falla", "Se activa con cualquier error de este flujo.\n**Credencial:** la misma del apartado 2.",
           ["Cuando algo falla", "Avisar del error"], color=3)
wf.sticky("## Pedidos: flujo completo\n**Antes de publicar:** elige la credencial de correo y cambia `REEMPLAZAR_CORREO`.\n\n"
          "**Probar:** `curl -X POST <URL de test> -H 'Content-Type: application/json' -d '{\"correo\":\"a@b.com\"}'`",
          name="Guía", color=7, width=620, height=220)

data = wf.to_dict()
data["id"] = ID          # el flujo se llama a sí mismo por este id
out = sys.argv[1] if len(sys.argv) > 1 else "04_single_canvas.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("Guardado:", out)
