---
tags: [modelo, diagramas, lienzo]
creado: 2026-11-28
actualizado: 2026-11-28
estado: en-curso
---

# Lienzo «Software Factory · diagramas» (copia versionada)

Volver a [[diagramas-fabrica]]

Copia en git del lienzo de Claude Design https://claude.ai/artifact/AwAuCkjgLVqRpcatthcU7j. El lienzo guarda un historial de versiones
al publicar (el 28/11 mostraba 20), pero no está confirmado que se pueda volver a una desde la interfaz: **git es el control de versiones**
(decisión de Juan Carlos, 28/11).

**Regla:** antes de cambiar el lienzo, exportar sus archivos aquí y hacer commit; después de publicar, volver a exportar y hacer commit
con el identificador de la versión nueva. Así cada versión queda en el historial y se puede comparar con `git diff`.

| Archivo | Lámina |
|---|---|
| `Main.dc.html` | 01 · Cómo funciona hoy |
| `Avance.dc.html` | 02 · Avance del plan hasta la meta |
| `Mejoras.dc.html` | 03 · Qué se logra con A, B, C y D |
| `Seguridad.dc.html` | 04 · Seguridad y equipo rojo |
| `Aislamiento.dc.html` | 05 · Aislamiento: E2B vs exe.dev |
| `Cloudflare.dc.html` | 06 · Tercera candidata: Cloudflare Sandboxes |
| `Agent37.dc.html` | 07 · Cuarta candidata: Agent37 |
| `Costo.dc.html` | 08 · Dónde está el costo de la Factory |
| `Automatizacion.dc.html` | 09 · Con Auto-start y /plan (en construcción) |
| `canvas.json` | Orden, posición y títulos de las láminas |

Los archivos del tipo de artefacto (`artifact-type/*`, `index.html`, `SKILL.md`) no se copian: son del editor y no se pueden cambiar.

## Versiones

| Fecha | Versión publicada | Qué cambió |
|---|---|---|
| 28/11 (exportada) | `1795923854-6942` | Contenido con estado al 07/11 (láminas 05–08 del 08–09/11). Copia de antes de actualizar |
| 28/11 | `1795928036-b345` | 01: E2B activo, revisión con Opus · 02: E2B y respaldo hechos, CC primer producto, Agenttia en pausa, bajar intervenciones en curso, DORA · 04: E2B hecho, hueco del `GH_TOKEN` · **09 nueva**: flujo con Auto-start, `/plan` y `/triage`. La 08 (costo) se deja como estaba: es la comparación del 08/11 |
