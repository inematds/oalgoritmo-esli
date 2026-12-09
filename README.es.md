# El algoritmo de Elon Musk · Kit Antes del AL5

![¿Por qué automatizas esto?](guia/assets/banner-es.jpg)

[Guía](https://inematds.github.io/oalgoritmo-esli/guia/es/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.es.md) · [Agente](agente/AGENTE.md)

🎬 Video en producción para el canal INEMA TDS.

Antes do AL5 es un kit de auditoría para quienes quieren decidir qué eliminar, simplificar o automatizar en un proyecto o una rutina. Indicas qué quieres revisar. En Claude Code, el agente `@agent-antes-do-al5` guía la auditoría. En Codex, la skill `$antes-do-al5` sigue los mismos pasos. Registras en la ficha el nivel propuesto y las evidencias de las pruebas. Para AL5, cuando el agente opera con autonomía dentro de límites definidos, el script `kit/verificar.py` señala los campos de evidencia pendientes. Si indicas en la ficha que una acción requiere aprobación previa, el script te avisa cuando el nivel propuesto es demasiado alto. La persona responsable revisa las evidencias y decide qué se puede delegar.

Walter Isaacson describe el método de los cinco pasos en la biografía *Elon Musk*. En este kit, la escala INEMA AL1–AL5 te orienta al elegir el nivel de autonomía. La guía de conversación y la ficha de preparación son nuestra aplicación práctica del método.

🎬 Videos del proyecto (en portugués)

- ¿Se puede copiar el método de Elon Musk? · [Ver el Short](https://www.youtube.com/shorts/8Cb0Nq9mjC0)

## El proceso de principio a fin

1. **Tú** eliges una rutina y describes su propósito, los pasos actuales, cuánto tiempo toma y qué pasa cuando falla.
2. **Tú y la IA** abren [el agente](agente/AGENTE.md), pegan el texto en el chat y recorren los cinco pasos. En Claude Code, pide que invoque a `@agent-antes-do-al5`. En Codex, abre el proyecto y usa `$antes-do-al5` después de iniciar una sesión que cargue las skills del repositorio.
3. **Tú** pruebas un cambio en una copia, mides el tiempo y los errores, y completas la [ficha](kit/ficha.json) con los resultados observados. Conserva los requisitos obligatorios y asegúrate de poder restaurar la rutina anterior.
4. **El script** ejecuta `python3 kit/verificar.py minha-ficha.local.json` y muestra los puntos pendientes de la propuesta.
5. **La persona responsable** valida las evidencias, define los permisos y autoriza el nivel. Si el riesgo exige aprobación antes de que la acción surta efecto, mantén la acción como máximo en AL3.

## Instalación técnica

El verificador usa Python 3.10+ y la biblioteca estándar. Los comandos se probaron en Linux con Python 3.12. El kit local es gratuito. Para la conversación, usa el chat o asistente al que ya tienes acceso.

```sh
git clone https://github.com/inematds/oalgoritmo-esli.git
cd oalgoritmo-esli
python3 -m unittest discover -s testes
python3 kit/verificar.py kit/casos/relatorio-completo.json
python3 kit/verificar.py kit/casos/relatorio-pendente.json
cp kit/ficha.json minha-ficha.local.json
```

El verificador comprueba que los campos obligatorios estén completos y respeta lo declarado sobre la aprobación previa. La persona responsable valida la calidad de la evidencia, el orden de los pasos y la autorización externa. El código de salida `0` indica que la ficha se puede remitir o que AL5 queda fuera del alcance. El código `1` indica que hay un punto pendiente o que se requiere aprobación previa. El código `2` indica que la entrada no es válida. Los casos del informe son ficticios.

## Aprendizajes y lecciones

- Si el resultado dejó de ser útil, puedes decidir retirar la rutina. Registra quién lo aprobó y en qué condiciones la restaurarías.
- La heurística del 10 % se refiere a la posibilidad de recuperar pasos eliminados. Conserva los controles obligatorios y valida las hipótesis en un entorno controlado.
- La revisión de AL5 continúa después de la entrega. Guarda la alerta, el procedimiento de recuperación, la verificación independiente, la evidencia de que se pudo revertir el cambio y la fecha para volver a evaluar su utilidad.

El [playbook](PLAYBOOK.es.md) explica cómo reconstruir y adaptar el protocolo.