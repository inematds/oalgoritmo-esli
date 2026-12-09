# Guía práctica · Antes del AL5

Antes do AL5 es un kit de auditoría para quienes quieren decidir qué eliminar, simplificar o automatizar en un proyecto o una rutina. Indicas qué quieres revisar. En Claude Code, el agente `@agent-antes-do-al5` guía la auditoría. En Codex, la skill `$antes-do-al5` sigue los mismos pasos. Registras en la ficha el nivel propuesto y las evidencias de las pruebas. Para AL5, cuando el agente opera con autonomía dentro de límites definidos, el script `kit/verificar.py` señala los campos de evidencia pendientes. Si indicas en la ficha que una acción requiere aprobación previa, el script te avisa cuando el nivel propuesto es demasiado alto. La persona responsable revisa las evidencias y decide qué se puede delegar.

```mermaid
flowchart LR
  A[Rutina y propósito] --> B[Cuestionar]
  B --> C[Eliminar en una copia]
  C --> D[Simplificar]
  D --> E[Medir tiempo y calidad]
  E --> F[Elegir el nivel]
  F --> G[Ficha y evaluación de la persona responsable]
```

## Antes de empezar

Usa un chat al que ya tengas acceso. Para usar la ficha verificable, necesitas Git y Python 3.10 o posterior. El kit usa únicamente la biblioteca estándar de Python y no tiene costo en diciembre de 2026. Los ejemplos se probaron en Linux.

## Estructura

- `agente/AGENTE.md` contiene las instrucciones que puedes usar en cualquier chat.
- `.claude/agents/antes-do-al5.md` y `.agents/skills/antes-do-al5/SKILL.md` son los puntos de entrada del proyecto para Claude Code y Codex.
- `kit/ficha.json` registra las cinco etapas y los siete controles.
- `kit/verificar.py` señala qué le falta a la ficha.
- `kit/casos/` contiene el ejercicio completo y su versión sin un plan para volver al proceso anterior.
- `testes/` cubre la derivación a la persona responsable, la aprobación previa, las evidencias vacías y los tipos de datos no válidos.

## 1. Prepara la carpeta · tú

Desde una carpeta vacía, ejecuta:

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git .
python3 -m unittest discover -s testes
```

La verificación debe mostrar seis pruebas con el resultado `OK`. Usa los archivos del kit como base para tu propia implementación.

## 2. Conversa con el agente · tú y la IA

Pega el contenido de `agente/AGENTE.md` y luego agrega esta solicitud:

> Revisa mi informe semanal. Una persona recibe los totales y otra hoja de cálculo repite exactamente los mismos datos. Haz las preguntas que puedan cambiar la decisión, aplica las cinco etapas en orden y propón una sola prueba reversible para la próxima semana. Marca como «por medir» todo lo que aún no he medido.

Comprueba que la respuesta identifique el propósito, quién recibe el informe, el tiempo que lleva la rutina y las consecuencias de un error. Confirma con la persona que recibe el informe antes de retirar la hoja de cálculo y conserva la plantilla anterior durante la prueba piloto.

## 3. Completa la ficha · tú y la IA

```sh
cp kit/ficha.json minha-ficha.local.json
```

Pídele a la IA lo siguiente: «Usa la ficha como estructura. Complétala con las evidencias que te di. Deja en blanco los campos para los que falte evidencia y dime cómo puedo conseguirla». Edita la copia y vincula cada evidencia con una prueba u observación. Si todavía estás evaluando otra forma de asistencia, usa AL1–AL4 en el campo de nivel.

## 4. Verifica la propuesta · script y persona responsable

```sh
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
python3 kit/verificar.py minha-ficha.local.json
```

El primer caso indica que la propuesta debe pasar a la persona responsable. El segundo muestra `controles.reversao`. Para tu propia ficha, usa los puntos señalados como lista de tareas para la próxima prueba piloto. La persona responsable debe revisar los registros citados, validar los permisos y formalizar su decisión.

## 5. Agenda la revisión · tú

Empieza con la próxima ejecución real y programa otra revisión cuando se cumpla el número de ciclos acordado. Registra el tiempo, los errores, los incidentes, las veces que se requirió intervención humana y si alguien todavía usa el resultado. Guarda ese historial en el espacio de trabajo autorizado. El kit se ejecuta bajo demanda. Para pausar la prueba piloto, desactiva el agente que ejecuta la rutina y restablece la versión manual que ya probaste.

## Si algo sale mal

- **La ficha no es válida.** Comprueba que los campos sean de texto o booleanos según el ejemplo y valida la sintaxis con `python3 -m json.tool minha-ficha.local.json`.
- **Falta un plan para volver al proceso anterior.** Prueba el regreso al proceso anterior en un entorno separado y registra el resultado.
- **La rutina cambió o dejó de ser útil.** Regresa al primer paso y valida su propósito antes de cambiar los permisos.