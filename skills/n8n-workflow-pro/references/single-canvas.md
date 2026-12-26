# Un solo flujo por apartados (estilo tutorial)

Contenido: cuándo usarlo · reglas del lienzo · llamarse a sí mismo · constructor · comprobación.

## Cuándo usarlo

Úsalo cuando el usuario pida "un solo flujo", "con apartados y colores" o "como los de YouTube", o cuando varias partes pequeñas del mismo proceso se entienden mejor juntas. Mantén sub-workflows separados si las partes se reutilizan en otros procesos, las mantienen personas distintas o necesitan ajustes distintos (zona horaria, tiempo límite, flujo de errores).

## Reglas del lienzo

- **Una nota de color por apartado**, detrás de sus nodos. Título numerado (`1. Entra un mensaje`) y tres datos: qué hace, cuándo se activa y qué credencial necesita.
- **Colores por tema, no uno por apartado.** Repite el color cuando el tema es el mismo: por ejemplo, verde para la entrada y salida de mensajes, azul para la IA, amarillo para pagos y formularios, rojo para avisos y errores, gris para la guía inicial.
- **Una descripción corta en cada nodo** (`notes`, visible con `notesInFlow`): qué hace en menos de 40 letras.
- **Una nota de inicio** con el índice de apartados y lo que falta conectar.
- Disparadores sin credencial todavía: déjalos desactivados (`disabled=True`) y dilo en su apartado. Así el resto se puede publicar.

## Llamarse a sí mismo

Al juntar sub-workflows, cada `Execute Workflow` puede apuntar al **id del propio flujo**:

1. Un solo `When Executed by Another Workflow`, con un campo `tarea`.
2. Un `Switch` por `tarea` que manda a cada apartado. Conecta también la salida de tarea desconocida a un **Stop and Error**.
3. Cada llamada envía `tarea` y sus datos.

Cuidados:

- Fija el `id` del flujo en el JSON para que las llamadas no cambien entre instancias.
- Comprueba que ninguna tarea termine llamándose a sí misma sin fin.
- Si un disparador entrega varios elementos (varios clientes en un mismo aviso), llama **una vez por elemento** (`mode: each`) para no mezclar sus datos.
- Un `Error Trigger` puede vivir en el mismo flujo; apunta `settings.errorWorkflow` a su propio id.

## Con el constructor

```python
wf.section("1. Entra el pedido", "Recibe el formulario.\nCredencial: ninguna.", ["Recibir pedido", "Validar"], color=4)
wf.section("2. Avisos", "Manda el correo.\nCredencial: SMTP.", ["Enviar correo"], color=3)
```

`section()` acomoda los nodos, calcula el tamaño de cada nota y apila los apartados. Ejemplo completo: `examples/04_single_canvas.py`.

## Comprobación

`validate_workflow.py` avisa si hay nodos encimados o notas que se cruzan. Después de importar, abre el lienzo y confirma que los títulos se leen y nada tapa los nombres de los nodos.
