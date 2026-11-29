---
tags: [modelo, metricas, dora]
creado: 2026-11-28
actualizado: 2026-11-28
estado: en-curso
item: FACTORY-11
---

# DORA en CC y Agenttia

Volver a [[README]] · Estado: [[00-estado-actual]] · Plan: [[plan-fabrica-2026-10-24]] · Costo: [[costo-por-item-2026-11-02]] ·
Modelo: [[modelo-arquitectura-agentica-2026-11-23]]

> **Decisión de Juan Carlos (28/11):** medir DORA **desde hoy**, en CC y en Agenttia, para tener contra qué comparar cuando la Factory
> entre a cada producto. Es la regla de "línea base antes del cambio".

## Por qué DORA, además de lo que ya medimos

DORA (DevOps Research and Assessment, hoy parte de Google Cloud) es el estándar para medir la entrega de software. Sus cuatro métricas
clásicas son: frecuencia de despliegue, lead time de cambios, tasa de fallos por cambio y tiempo de recuperación. Su versión reciente
suma una quinta, la confiabilidad.

Las dos familias miden cosas distintas:

| Nivel | Pregunta | Métricas | Dónde |
|---|---|---|---|
| **Ítem (la Factory)** | ¿El trabajo con agentes funciona? | Intervenciones humanas, costo por ítem, rondas de *request changes*, tiempo por etapa | [[costo-por-item-2026-11-02]], [[fase-4-e2b-y-version-de-mastra-2026-11-16]] |
| **Producto (DORA)** | ¿La entrega a producción mejora o empeora con la Factory? | Las cuatro de DORA | Esta nota |

DORA se mide **por producto**, no en `factory-sandbox`: ahí nada llega a producción.

## Cómo se mide en cada producto

| Métrica | CC (`alephart/conversion-platform`, rama `master`) | Agenttia (`Alephart-Co/agenttia-platform`, rama `main`) |
|---|---|---|
| Frecuencia de despliegue | PRs fusionados a `master` (sin los de versión). Desde el 07/11, Railway despliega `agent` con *Wait for CI* | Sin producción: **0** hasta el primer despliegue |
| Lead time de cambios | Primer commit del PR → merge a `master`. **Falta** merge → deploy (Railway) | Igual, cuando haya producción |
| Tasa de fallos por cambio | PRs `hotfix/*` o `fix/*` directos a `master` ÷ cambios (cota superior) | Igual |
| Tiempo de recuperación | **Sin dato:** necesita Sentry en CC (3.2) o la hora del incidente en Plane | Igual |

**Por qué son aproximadas:**
- La sesión no lee la API de despliegues de GitHub ni de Railway: un "cambio a producción" es un PR fusionado a la rama de producción.
- Un fix directo no siempre arregla el último despliegue: puede ser un bug viejo o un ajuste chico (p. ej. el #206, ampliar el
  day-picker). Por eso la tasa de fallos es una **cota superior**.
- Los PRs de solo documentación cuentan como cambio (CC despliega todo desde `master`).

**Script:** `experiments/dora/medir-dora.py <owner/repo> <rama> <desde> <hasta>` (necesita `gh` con lectura del repo). Escribe el
resumen y un CSV por PR.

## Línea base de CC (28/11, antes de la Factory)

Datos: [`experiments/dora/linea-base-cc-2026-11-28.csv`](../../experiments/dora/linea-base-cc-2026-11-28.csv) (90 días, 29 PRs).

| Métrica | 90 días (30/08–28/11) | 30 días (29/10–28/11) |
|---|---|---|
| Cambios a producción | 29 (11 releases, 11 fixes directos, 7 otros) | 8 (7 releases, 1 fix) |
| Frecuencia | 2,2 por semana · 19 días con despliegue | 1,8 por semana · 7 días |
| Lead time (primer commit → merge) | mediana 1,6 h · p75 47 h | mediana 7,3 h · p75 47 h |
| Tasa de fallos (cota superior) | 38 % | 12 % (el único fix, #273, fue el cambio de dominio planeado: la real es ~0 %) |
| Tiempo de recuperación | sin dato | sin dato |

**Lo que dicen:**
- **Septiembre y principios de octubre fueron de incidentes** (MARCELA, IMEC, EMA, RAG): 11 fixes directos, varios a `master` sin pasar
  por `cc-stage`. Desde el 10/10 el flujo pasa por `cc-stage` y los fixes directos casi desaparecen.
- **El lead time tiene dos modos:** los fixes salen en minutos (mediana 0,1 h; dos tardaron 21 y 71 h) y los releases en días
  (mediana 21 h, p75 ~109 h, máximo 257 h).
- **Los últimos 30 días incluyen el congelado del 23–28/11** y la semana sin despliegues de producción: la frecuencia baja por eso.

## Agenttia

Sin producción (en pausa desde el 16/11; `main` arrancó con un solo commit). La línea base es **0 despliegues**. Se empieza a contar
con el primer despliegue a producción, con el mismo script y la rama `main`. No hay acceso al repo desde esta sesión: correrlo el día
que tenga producción.

## Ritmo y regla de decisión (propuesta, a confirmar)

- **Ritmo:** correr el script **cada mes** (ventana de 30 días) y anotar la fila en la tabla de abajo. También al cerrar cada ítem
  de la Factory en un producto.
- **Regla de decisión** (escrita antes de ver resultados, para cuando la Factory entre a CC): en las ventanas de 30 días con ítems de
  la Factory, la **tasa de fallos no sube** frente a la línea base del 29/10–28/11 y el **lead time de los fixes no pasa de 1 día**.
  Si se rompe dos meses seguidos, se revisa el carril antes de sumar ítems. **Por confirmar con Juan Carlos.**

## Huecos para que DORA sea completo

1. **Tiempo de recuperación:** Sentry en `apps/agent` (3.2, sin fecha) o, mientras tanto, registrar en Plane la hora de inicio y de
   cierre de cada incidente.
2. **Merge → deploy:** leer los despliegues de Railway (API o exportación manual) para el lead time real.
3. **Distinguir fixes por regresión de fixes de bugs viejos:** una etiqueta en el PR (p. ej. `regresion`) haría exacta la tasa de fallos.
4. **Confiabilidad (la quinta métrica):** `/health` y errores de Sentry cuando exista.

## Registro mensual

| Ventana | Producto | Cambios | Por semana | Lead time mediana / p75 (h) | Tasa de fallos | Recuperación | Ítems de la Factory |
|---|---|---|---|---|---|---|---|
| 29/10–28/11 | CC | 8 | 1,8 | 7,3 / 47,1 | 12 % (~0 %) | sin dato | 0 |
| 29/10–28/11 | Agenttia | 0 | 0 | — | — | — | 0 |
