---
tags: [estado, handoff]
actualizado: 2026-11-28
---

# Estado actual — leer primero al iniciar una sesión nueva

Volver a [[README]]

> Este archivo es el **traspaso entre sesiones**. Al empezar una conversación nueva: leer este
> archivo y el [[README]]. Al cerrar una sesión: actualizarlo.
> **Fuente de verdad del producto:** Plane (comentarios por fase) y el repo (`master`, `docs/tasks/`).
> Este archivo resume; no duplica.

## Dónde estamos (16/11, al retomar tras 8 días)

**Plan vigente:** [[plan-fabrica-2026-10-24]] · **Decisiones:** [[consolidacion-2026-10-23]] (A–E, cuentas de GitHub, seguridad de las skills).
El historial de sesiones está abajo, de la más nueva a la más vieja.

| Frente | Estado |
|---|---|
| **Fábrica (FACTORY-11)** | Fases 1 y 2 cerradas. **Fase 3, bloque 1 cumplido (29/10):** el issue #19 de `factory-sandbox` llegó a Done en `https://factory.alephart.co` (Railway) con el bot de producción `agenttic-factory[bot]`: triage → plan v1 (AJUSTAR) → v2 (APROBAR) → build (PR #20) → review → merge. La tarjeta de Review la crea el webhook. Runbook: `factory-server/docs/runbook-railway.md` |
| **Gate de merge** | **Bloque 2 cerrado (02/11).** `factory-verdict` reforzado contra bots (PR #18) y con **tope de rondas como gate** (PR #23): desde 2 rondas, el *approve* de la Factory necesita además una review *Approve* de una persona con escritura sobre el mismo head. Probado en vivo con el bot de producción: camino feliz, commit tras *approve* y *request changes* → rojo → corrección → verde (PR #22). Las 2 rondas y la aprobación humana, con 12 pruebas en el repo (`test/factory-verdict.test.js`); en vivo, pendientes de que ocurran |
| **Skills** | Regla de confianza (PR #5) y skills del 30/10 (PR #8 de `factory-server`: planes en comentarios nuevos, comentarios editados, hilo sin `/tmp`, Intake definido) **probadas en el #21** |
| **Plane ↔ Factory (B)** | Decidido. Hecho: `origen:plane`. Falta: proyecto SANDBOX, labels `destino:*`, invitar a Nicole (*Triage*) |
| **CC** | Piloto en producción. **3.1 cerrado (07/11):** el runtime despliega por la integración de GitHub con *Wait for CI*: `cc-agent` ← `cc-stage` (PLATFORM-74) y `agent` ← `master` (PLATFORM-75, ADR 039). Producción ya no usa Config as Code. **REQUEST-9 sigue abierto** por el environment `staging` de Agenttia (vence el **2026-12-01**). Congelado 23–28/11 (congreso de EMA): el autodeploy de producción se apaga del 22 al 29/11. REQUEST-10 Done. C (Sentry) sin fecha |
| **Separación CC / Agenttia** | **Punto 3 en curso.** ADR 040 *Propuesto* (sin commit) con 4 decisiones abiertas. Supabase ya separado por producto (08/11). Repo de Agenttia creado en `Alephart-Co` con la antigua `stage` de CC, rama principal `main` (09/11); su ruleset no se aplica en Free |

**Siguiente — al 28/11 (fase 4 en uso; ver entradas del 21, 22 y 28/11):**
- **Hecho:** E2B activo (4.1) y respaldo diario a R2 con restauración probada (4.1b). Primer recorrido completo en E2B (#27 → PR #28).
- **Pendiente de cierre del 22/11:** costos del 22/11 leídos el 23/11 (~USD 4,4 el ítem, ver entrada del 23/11); PR #16 desplegado el 22/11
  (esa vez llegó la alerta, como se esperaba): comprobar en el redeploy siguiente que ya no llega; *squash* obligatorio solo en los
  repos de producto (decisión de Juan Carlos, 22/11: en `software-factory` y `factory-sandbox` se decide en cada merge, como hábito); en el próximo ítem, confirmar que el autor del commit ya sale `agenttic-factory[bot]`.
- **En curso: bajar las intervenciones humanas sobre la 0.24, para seguir midiendo** (decisión de Juan Carlos, 22/11; plan cerrado el 28/11).
  Hoy son 6–7 por ítem: Investigate, responder el triage, mover a Planning, lanzar la revisión del plan, Build, lanzar la Review y merge.
  - **Rama 1 · `factory-11/auto-start`** (en `factory-server`): reglas propias de comentarios y ediciones sin re-triage, y *Auto-start runs*
    encendido solo en el proyecto de `factory-sandbox`. Saca Investigate y lanzar la Review.
  - **Rama 2 · `factory-11/regla-plan`:** `/plan` de una persona con escritura, con la tarjeta en Triage → Planning (responder = aprobar);
    `/triage` rehace el triage. **Sin comando no pasa nada, y editar o borrar tampoco hace nada** (decisiones del 28/11).
  - **La revisión del plan sigue manual, con Opus en una sesión nueva** (decisión del 28/11): el GitHub Action quedó descartado porque
    dejaría la llave de Anthropic fuera de la Factory. Resultado esperado: **4 intervenciones** (`/plan`, revisión del plan, Build y merge).
  - Cada rama, una a la vez, probada con un issue nuevo de `factory-sandbox`, midiendo tiempos y costo frente al #27. Detalle en la entrada del 28/11.
- **Medir DORA cada mes** en CC y Agenttia (`experiments/dora/medir-dora.py`, registro en [[dora-cc-y-agenttia]]); próxima: ~28/12.
  Confirmar la regla de decisión antes de que la Factory entre a CC.
- **Después: subir Mastra de la 0.24 a la 0.29** (ítem propio en FACTORY). Leer el changelog 0.25–0.29, rehacer el tablero y el gate
  `plan:aprobado`, configurar `coAuthor` y probar en local con la base restaurada desde R2 antes de desplegar. Ver
  [[fase-4-e2b-y-version-de-mastra-2026-11-16]]. Las automatizaciones de la 0.24 se rehacen sobre el mecanismo nuevo.
- **También:** limpieza periódica de sandboxes pausadas (vía probada: borrar sesiones de tarjetas cerradas desde la Factory; cada ítem
  deja 2), medir el monorepo y bajar el plazo de E2B si alcanza.

**Siguiente — al 16/11 (orden del 07/11, histórico):**
1. ~~3.1 de CC en staging y producción~~ **hecho (07/11).** Queda por ver en vivo el primer merge a `master` que toque el runtime.
2. **Cerrar el punto 3 (separación)** — decisiones, dominio y merges hechos el 16/11; queda el commit del ADR:
   - Hacer commit de lo preparado el 08/11, que está **sin commit en el checkout de CC, hoy en `master`**: ADR 040 y los docs de
     Supabase (`ENVIRONMENTS.md`, `AGENTS.md`, `README.md`, `.claude/agents/*`, `package.json` con `supabase:link:stg` → cc-staging).
     Crear rama desde `cc-stage` antes del commit.
   - Decidir las 4 abiertas del ADR 040: cuenta de Cloudflare de CC, workspace de Railway de CC, historial del repo (`refs/pull/*`
     de `stage`) y dominio del runtime de CC (propuesta `agent.conversionchat.co`, después del 29/11). Con eso pasa a *Aceptado*.
   - Hacer commit del vault (este archivo) y revisar el `.vscode/settings.json` borrado en `software-factory`.
3. **Punto 4 — Agenttia: staging y workspace de Railway. Fecha dura 2026-12-01** (quedan 15 días, con el congelado del 23–28/11
   en medio). Sacar el environment `staging` del proyecto de CC; si el workspace **Agenttia** no está listo el **25/11**, pasar sus
   settings al dashboard (~10 min) y cerrar REQUEST-9. Antes del primer push del repo de Agenttia: revisar los workflows heredados.
4. **Protección de ramas:** decidir GitHub Team en `Alephart-Co` (Agenttia) y GitHub Pro en `alephart` (CC), o seguir con CI +
   *Wait for CI* como compensación (ADR 037).
5. **Fase 4 de la Factory: E2B**, con alternativas de costo (en Hobby las sesiones duran máximo 1 h; Pro ~USD 150/mes). Junto con 4.1b
   (respaldo a R2).
   Incluye la **limpieza periódica de sandboxes pausadas** (pendiente del 16/11) y las decisiones abiertas de
   [[fase-4-e2b-y-version-de-mastra-2026-11-16]].
6. **E1 · escáneres de seguridad en CI.**
7. Cuando el ADR 040 quede aceptado: sacar del vault las notas de producto ([[separacion-cc-agenttia]], [[plan-separacion-infra]])
   y dejar un enlace al ADR (el vault es de la fábrica).

**Pendientes fuera del orden (siguen en pie):**
- FACTORY-12: revisar Mastra 0.26; después modelo por etapa (2), carril express (3) y memoria observacional (4). Ver [[costo-por-item-2026-11-02]].
- `factory-server` PR #11 (arranque como `node`, `/data` recursivo) y PR #10 (espera a Postgres): confirmar que están fusionados y desplegados.
- WorkOS: branding y nombre del equipo. Costo de la primera semana de Railway frente al Droplet. Cerrar la fase 3 (comentario en FACTORY-11).
- Pendientes de B: proyecto SANDBOX en Plane, labels `destino:*`, invitar a Nicole (*Triage*).
- CC: 3.2 Sentry (no entró en el orden del 07/11). GitHub Pro en `alephart` para proteger `master` y `cc-stage`; con eso, el paso 4 de
  `VERSIONING.md` pasa a PR. Opcional: watch path `!apps/agent/**/*.md` (hoy un cambio solo de `.md` en `apps/agent` despliega sin CI).

**Fechas:** 22/11 apagar el autodeploy de `agent` (producción) en Railway · 23–28/11 congelado por EMA · 29/11 prenderlo ·
**2026-12-01** Railway deja de leer Config as Code. Los recordatorios del 22 y el 29 están en Google Calendar.

**Recordatorios:** revisar *Auto-approve tools* después de cada deploy (el 01/11 siguió activo tras un redeploy; falta confirmar si ahora persiste). *Interaction limits* de `factory-sandbox` vencen el **2027-04-27**. No empujar commits a un PR de la Factory: el builder los revierte (el 02/11 revirtió el segundo commit roto a los 4 s; el primero, ese día y en el #25, no lo revirtió).

## 28/11 (22:40) — plan para bajar intervenciones en la 0.24 (decidido, sin código todavía)

- **Revisión del plan: sigue manual, con Opus en una sesión nueva de la Factory** (decisión de Juan Carlos, 28/11). Se descartó el
  GitHub Action con Opus: la llave de Anthropic quedaría viva en un job que lee texto de issues (lo puede escribir cualquiera) y una
  inyección podría sacarla en un comentario. **Regla de Juan Carlos: ninguna llave queda expuesta fuera de la Factory.** Se retoma
  cuando Mastra deje elegir modelo por etapa, dentro del servidor.
- **Sin `/plan` no pasa nada** (decisión de Juan Carlos, 28/11): una respuesta al triage sin `/plan` no rehace el triage ni mueve la tarjeta.
- **Hallazgos al leer el código de la 0.24** (`integrations/github/default-rules.js` y `rules/dispatcher.js`):
  - La regla por defecto de `issueCommentCreated` pide re-triage con cualquier comentario de una persona con escritura si la tarjeta está
    en Triage **o en Planning**. Con *Auto-start* apagado queda propuesta; encendido arranca sola (en Planning, un triage en paralelo al
    plan). Por eso la regla propia va en la misma rama que *Auto-start*.
  - Un evento de GitHub que mueve una tarjeta a una fase de trabajo pide permiso salvo con *Auto-start* (o la tarjeta armada): la regla
    `/plan` depende de *Auto-start*. El orden auto-start → `/plan` es obligatorio, no de gusto.
  - Con *Auto-start*, los issues de autores sin permiso siguen pidiendo aprobación; la review de un PR de la Factory no pide permiso.
  - *Auto-start runs* es un ajuste por proyecto en la UI, no código: se enciende solo en el proyecto de `factory-sandbox`.
- **Editar y borrar (decisión de Juan Carlos, 28/11): no pasa nada.** `issueEdited`, `issueCommentEdited` e `issueCommentDeleted` piden
  re-triage por defecto y con *Auto-start* arrancarían solos: la rama 1 los reemplaza. Una edición no dice qué se quiere (corregir,
  hacer o deshacer) y las skills ya citan la hora de edición. **Para rehacer el triage: comentar `/triage`** con la tarjeta en Triage
  (va en la rama 2, junto a `/plan`). Arrepentirse de algo = comentario nuevo.
- **Lienzo de Claude Design con control de versiones en git** (decisión de Juan Carlos, 28/11): `vault/03-modelo/lienzo/`. Se exporta
  antes y después de cada cambio. **Lienzo al 28/11** (versión `1795928036-b345`): láminas 01, 02 y 04 al día y 09 nueva (flujo con
  Auto-start, `/plan` y `/triage`).
- **Hecho hoy:** commit del vault (`da89f55`, entrada del 23/11) y diagramas al 28/11 ([[diagramas-fabrica]]). El push se hace desde la
  sesión en la nube (la VM del escritorio no tiene SSH). El lienzo de Claude Design también quedó al 28/11.
- **Entrada (confirmado, ya estaba decidido el 24/10):** la puerta única es Plane. Sentry → Intake de Plane (`sentry-to-plane`, con OK)
  → triage de producto → `destino:factory` → issue en GitHub → Factory. Sentry no abre issues ni entra a la Factory directo. Los
  puentes son del bloque 5; antes faltan Sentry en CC (3.2), SANDBOX y `destino:*`.
- **DORA desde hoy, en CC y Agenttia** (decisión de Juan Carlos, 28/11): línea base de CC antes de la Factory en
  [[dora-cc-y-agenttia]] (30 días: 8 cambios, 1,8 por semana, lead time mediana 7,3 h, tasa de fallos 12 % como cota). Agenttia: 0
  (sin producción). Script en `experiments/dora/`. Falta: tiempo de recuperación (Sentry) y merge → deploy (Railway). La regla de
  decisión está propuesta y **falta confirmarla**.
- **Nota nueva [[modelo-arquitectura-agentica-2026-11-23]]:** el análisis del 23/11 (mapa del modelo frente a la SF, carriles, plugins,
  huecos) no estaba en el vault. Sus 6 preguntas siguen abiertas.

## 23/11 (08:50) — costos del #27 (22/11) leídos

- **Anthropic** (llave `factory-agenttia-prod`, workspace `factory`, 22/11 UTC): **USD 4,48** = Sonnet 5.5 4,43 + Haiku 4.5 0,05; sin Opus,
  como se esperaba. Menos la verificación de las 05:00 UTC (~0,32) → **~USD 4,16 el ítem**.
- **E2B** (22/11 GMT-5): **USD 0,30**, 4 sandboxes, 3,68 vCPU-h y 7,36 GiB-h → 1,84 h de sandbox a 2 vCPU / 4 GiB (~USD 0,166/h).
  Las 4 = verificación (~13 min, ~0,04) + Work + Review + revisión del plan. **~USD 0,27 el ítem** (estimado: 0,30).
- **Total del ítem ≈ USD 4,4; E2B pesa ~6%.** Confirma la comparativa del 08/11: el ahorro está en los tokens.
- **E2B cobra reloj, no trabajo:** ~1,6 h de sandbox para un ítem de 59 min con ~25 min de trabajo. El tiempo muerto (pausa de 28 min)
  se paga mientras la sandbox no se pause. Las pausadas **no se cobran** (docs de E2B): la limpieza es por higiene y seguridad, no por costo.
- **No comparable todavía con el #24 (USD 4,86):** la revisión del plan corrió con Sonnet; con Opus (decisión del 22/11) el ítem subiría.
  Sonnet pasó de 3,12 a ~4,1 incluyendo esa revisión: sin costo por etapa no se sabe si pesó la revisión, el build fallido por identidad
  git o algo de E2B. Detalle y lo que falta en [[costo-por-item-2026-11-02]].

## 22/11 (11:40) — primer recorrido completo en E2B: issue #27 → PR #28

Issue chico real (`parseCOP` leía "$2MM" como 2). Horas de Bogotá:

| Hora | Paso | Min |
|---|---|---|
| 10:24 | Issue abierto | 0 |
| 10:25 | Triage | 1 |
| 10:33 | Respuesta de Juan Carlos (3 decisiones) | 8 |
| 10:34 | Plan v1 | 10 |
| 10:39 | Revisión del plan (**Sonnet 5.5**, sesión nueva): APROBAR + `plan:aprobado` | 15 |
| 10:42 | Build → commit y PR #28 (71 pruebas) | 18 |
| 10:44 | Review: approve | 20 |
| 10:50–11:18 | Pausa: PR #15, PR #16, redeploy y caída de GitHub | — |
| 11:18:00 | Commit de prueba de una persona (rompe 1 prueba) | — |
| 11:18:29 | Re-review: request changes (29 s) | — |
| 11:19:29 | Builder corrige (`8dccd56`) y re-review: approve; `factory-verdict` verde, 1 ronda | — |
| 11:23 | Merge (sin squash, por error) → issue cerrado | 59 |

**Hallazgos:**
- El flujo en E2B se comporta igual que en local; el agente trabaja en minutos. Sin el tiempo muerto, el ítem habría salido en ~25 min.
- **Identidad de los commits:** el build falló por falta de identidad git en E2B y el agente se puso `mastra-platform[bot]` por su
  cuenta. PR #15 (variables `GIT_AUTHOR_*`/`GIT_COMMITTER_*`): el *committer* ya sale `agenttic-factory[bot]`; el *autor* siguió
  `mastra-platform[bot]` porque el agente lo pasó explícito (probablemente heredado de su primer intento en la misma sesión).
  Verificar en el próximo ítem con una sesión nueva.
- **`Co-Authored-By: mastra-platform[bot]`** en los commits: lo pide el prompt base de Mastra y en la 0.24 el nombre está fijo en
  `factory.js`. Recomendación: aceptarlo por ahora; revisar con la 0.28. **Decisión de Juan Carlos pendiente.**
- **Merge sin squash** dejó en `main` el commit roto de prueba. Configurar los repos (empezando por `factory-sandbox`) para permitir
  solo *squash merging*.
- **Falsa alerta "Deploy Crashed"** en cada redeploy: `pnpm` sale con error cuando Railway detiene el contenedor viejo. PR #16
  (fusionado, **sin desplegar**): salida 0 en una detención pedida; una caída real sigue saliendo con error. Se verifica en el
  redeploy siguiente al que lo despliegue.
- **Sandboxes al cerrar:** 0 corriendo y 2 pausadas (Work y Review); la de la revisión del plan se borró con su sesión. Dato para la limpieza.
- **Costos: por leer el 23/11.** E2B consolida con retraso (el 22/11 solo mostraba ~13 min, de la verificación de la noche). Estimado
  E2B del ítem: ~USD 0,30 con plazo de 60 min. Anthropic: el 22/11 UTC incluye la sesión de verificación de las 05:00 UTC (~78 mil
  tokens de entrada, ~USD 0,32): restarla. Todo el ítem corrió con Sonnet 5.5 (y Haiku de la memoria): no debe aparecer Opus.
- **Revisión del plan con Sonnet en el #27:** solo para medir tiempos y costos con la 0.24. **Decisión de Juan Carlos (22/11): la
  revisión del plan la hace Opus u otro modelo distinto al del plan.** Como ni la 0.24 ni la 0.29 permiten elegir modelo por etapa,
  ese paso sigue manual (sesión nueva con otro modelo); la automatización de "lanzar la revisión del plan" queda descartada por ahora.
- **Subir Mastra pronto (Juan Carlos):** la estable ya es la **0.29.0 (17/11)**, con `@mastra/core` 1.84.0 y `@mastra/code-sdk` 1.19.1.
  Trae `coAuthor` configurable (#30485: resuelve el `Co-Authored-By`), descarga de sesiones inactivas de la memoria del servidor y
  arreglos de reviews repetidas (#30559, #30691). No trae modelo por etapa.

## 22/11 (00:57) — 4.1 activo: la Factory corre en E2B

- PR #14 fusionado y desplegado; en `factory`: `E2B_API_KEY` y sin `FACTORY_SANDBOX_PROVIDER`. Cuenta E2B Hobby (región `us-west-1`).
- **Verificado con una sesión nueva sobre `factory-sandbox`:** kernel de E2B, 2 vCPU, ~3,9 GB, usuario `user`. Variables en la sandbox:
  solo las de E2B, `GH_TOKEN` y las del sistema; **ningún secreto del servidor**. La plantilla del repo (`mastra-repo-…`) quedó *Internal*.
- **Sigue:** recorrido completo con un issue nuevo de `factory-sandbox` (runbook 8.4), midiendo el comando más largo, cuántas sandboxes
  quedan pausadas y el consumo de E2B. Antes de instalar la App en CC: comprobar a qué repos da acceso el `GH_TOKEN` (cubre toda la
  instalación de la App, no solo el repo de la sesión).

## 22/11 (00:15) — 4.1b cumplido: respaldo diario a R2 con restauración probada

- Bucket `agenttic-factory-backups` (cuenta actual de Cloudflare) con regla de ciclo de vida: borra `factory/` a los 30 días.
- Servicio `backup` en el proyecto de Railway de la Factory, cron `0 8 * * *` (03:00 Bogotá), `DATABASE_URL=${{factory.DATABASE_URL}}`
  (con `${{Postgres.…}}` la referencia no resolvió). Primer respaldo: 2,7 MB, 357 objetos, `pg_dump` 18.7.
- **Restauración probada (22/11)** con Podman en la Mac de Juan Carlos: 76 tablas; 1 secreto cifrado, descifrado con la llave del gestor.
- **Para vigilar:** el primer intento de subida a R2 dio `501 NotImplemented` y el reintento entró (rclone 1.60 de Debian). Si se repite,
  instalar un rclone reciente en `deploy/backup/Dockerfile`. `mastra_schedule_triggers` tiene ~34 mil filas (de lejos la tabla más grande):
  revisar por qué crece y si hay que limpiarla.
- **Sigue:** E2B (runbook de Railway, sección 8).

## 21/11 — fase 4 lista para activar: PR #14 de `factory-server`

- **Decidido (16/11, cerrado hoy):** respaldo con servicio cron en el proyecto de Railway, bucket en la cuenta actual de Cloudflare
  (`agenttic-factory-backups`, retención 30 días) y prueba de restauración en local con Docker.
- **PR #14** (`factory-11/fase-4-e2b-respaldo`): E2B con 60 min y 4 GB por defecto, `E2B_API_KEY` en `.env.schema`, servicio `backup`
  (`deploy/backup/`), prueba de restauración que descifra los secretos sin mostrarlos, y runbook de Railway secciones 6 (respaldo) y 8 (E2B).
  Pruebas del repo en verde; respaldo probado con Postgres local. **Sin probar:** la imagen del servicio `backup` y la subida real a R2.
- **Lo que sigue (Juan Carlos):** bucket y token de R2 (6.1), servicio `backup` y primera ejecución (6.2), prueba de restauración (6.3),
  cuenta E2B Hobby (8.1), merge del #14 y cambio de variables (8.2), verificación (8.3) y recorrido con medición (8.4).
- ~~Hueco: el commit `f04e81f` no llegó a `master`~~ — sí llegó, con el PR #13 (verificado el 22/11).

## 16/11 (22:30) — fase 4: proveedores de sandbox, dos correcciones y versión de Mastra

Detalle, tablas y fuentes en [[fase-4-e2b-y-version-de-mastra-2026-11-16]]. **Solo lectura de código y changelog: nada se cambió ni se probó.**

- **Activar E2B no pide código:** `E2B_API_KEY` en Railway, quitar `FACTORY_SANDBOX_PROVIDER` y redesplegar. El cambio es global
  (también `factory-sandbox`). Falta declarar `E2B_API_KEY` en `.env.schema`.
- **Corrección 1:** la llave de Anthropic **no** entra a la sandbox (el agente corre en el servidor; solo se inyecta `GH_TOKEN`).
  El riesgo real es el `GH_TOKEN`; falta verificar si va acotado al repo.
- **Corrección 2:** la hora de Hobby es de ejecución continua y se reinicia al pausar; no es por sesión. El riesgo es el plazo
  (`idleTimeoutMinutes`, 5 por defecto), que no se extiende con la actividad: puede congelar un comando largo. Se mide el comando y el
  turno más largos, no la sesión.
- **La 0.24 ya detiene la sandbox al terminar la tarjeta** (Done o Canceled). Entre etapas queda encendida hasta el plazo: centavos por despertar.
- **Mastra estable es la 0.28.0 (12/11).** Subir rompe el gate `plan:aprobado` y el arranque (`work-board.ts`, `index.ts`), retira el
  tablero Review, cambia triage, plan y build, y migra la base. No es una sesión: merece su propio ítem, con el respaldo hecho antes.
- **Decidido (16/11, 22:53):** E2B sobre la 0.24, con la subida a la 0.28 como ítem aparte después del respaldo; primer recorrido con
  60 min y 4 GB; se sigue con la llave del workspace `factory`; el monorepo se mide después del primer recorrido.
- **Por hacer (decidido el 16/11): limpieza periódica de sandboxes pausadas.** E2B las conserva sin vencimiento y Mastra solo las
  destruye al borrar la sesión. Criterio, vía, dónde corre y frecuencia: por definir (sección "Pendiente" de la nota).
- **Abierta:** respaldo (opción, cuenta de Cloudflare y prueba de restauración). Por definir: el cómo de la limpieza de sandboxes.

## 16/11 (noche) — Agenttia en pausa; la fábrica pasa a CC

- **Decisión de Juan Carlos:** pausar el staging de Agenttia y concentrarse en llevar la Factory a CC. Cambia el plan del 24/10
  ("la Factory no entra a CC hasta después del primer ítem de Agenttia"): **CC pasa a ser el primer producto**.
- **Agenttia queda así:** proyecto Railway `agenttia-runtime`, environment `staging`, servicio `agenttia-platform` conectado a
  `Alephart-Co/agenttia-platform` rama `stage`, con cambios sin aplicar; buckets R2 `agenttia-prod`, `agenttia-staging`,
  `agenttia-agent-media` (falta `agenttia-agent-media-staging`, tokens por entorno y copiar objetos desde los buckets de CC).
- **Riesgo aceptado mientras dure la pausa:** el environment `staging` del proyecto Conversion (Agenttia) lee Config as Code y
  **deja de desplegar el 2026-12-01**. No afecta a CC. Plan B de ~10 min: pasar sus settings al dashboard; REQUEST-9 sigue abierto.

## 16/11 (noche) — orden confirmado: E2B y respaldo primero

- **Juan Carlos:** primero E2B (4.1) y respaldo (4.1b), que sirven a los dos productos; después se elige producto.
- **La comparativa de aislamiento ya existe** (chat "Comparativa E2B vs exe.dev", 08–09/11; lámina *05 · Aislamiento* del lienzo en
  Claude Design). No estaba en el vault. Conclusiones: con los datos de la fase 3 (~USD 7 por ítem en tokens), el sandbox casi no pesa
  en el costo total (USD 7–15/mes a 90 ítems frente a ~USD 630 en tokens); el ahorro está en los tokens. Pesa más el esfuerzo de
  integración que el precio por hora. exe.dev es más barato por hora y no deja ver las llaves del modelo a la VM, pero no tiene SDK.
  También se miraron Cloudflare Sandboxes, AWS AgentCore, Azure, GKE Agent Sandbox y Agent37.
- **Ojo con E2B:** la llave del modelo entra a la sandbox para que Claude Code funcione → llave de Anthropic aparte, con límite de
  gasto, solo para los runs.
- **Siguiente:** confirmar qué proveedores soporta la versión de Mastra Factory desplegada (`FACTORY_SANDBOX_PROVIDER=local` hoy;
  `factory-server` ya trae `@mastra/e2b`); cuenta de E2B Hobby y recorrido en `factory-sandbox`; medir si la hora por sesión alcanza
  con el monorepo real.

## 16/11 — ADR 040 aceptado y runtime de CC en `agent.conversionchat.co`

- **Decisiones del ADR 040 (Juan Carlos):** Cloudflare: cuenta nueva solo de CC **después del 29/11** (hasta entonces sigue en la
  cuenta actual, junto a `agenttia.me`). Railway: el proyecto de CC se queda en el workspace actual; Agenttia ya tiene su workspace
  **Agenttia**. Historial: se aceptan los `refs/pull/*` de `stage` en CC; `Alephart-Co/agenttia-platform` arrancó con un solo commit
  ("Base de Agenttia", ramas `main` y `stage`). ADR 040 pasa a *Aceptado* (archivo aún sin commit).
- **Dominio hecho:** `agent.conversionchat.co` en el servicio `agent` de producción (`/health` ok), `AGENT_RUNTIME_URL` en admin y portal
  (dashboard + `hotfix/runtime-conversionchat`) y webhooks de WasenderAPI movidos. `agent.agenttia.me` queda un tiempo en el servicio
  mientras se pone en marcha Agenttia.
- **Hallazgos:** el filtro `@host` de los HTTP logs de Railway no funcionó en el dashboard; la prueba de que nadie usa el dominio viejo
  es la configuración de cada cliente (WasenderAPI, `imec-scraper`, Workers). La rama `docs/*` choca en CC con una rama remota `docs`:
  se usa `chore/*`. `agenttia-platform` solo trae `release.yml` (sin `ci.yml`).
- **Hecho el 16/11:** fusionados `chore/supabase-por-producto` (→ `cc-stage`) y el hotfix (→ `master`, y `master → cc-stage`);
  `PRICES_INGEST_URL` de producción de `imec-scraper` cambiado. **Queda:** commit del ADR 040 y retirar `agent.agenttia.me` cuando
  Agenttia no lo necesite (si Agenttia lo reutiliza: quitarlo primero del servicio de CC).

## 08/11 — punto 3: CC separado de Agenttia (ADR 040) y Supabase por producto

- **Criterio (Juan Carlos):** CC y Agenttia son productos distintos; ambos los construye la SF, que no es parte de ninguno.
  No hay flujo de código entre los dos. Los ADR tratan solo del trabajo técnico.
- **ADR 040** en `conversion-platform` (`docs/adr/040-cc-separado-de-agenttia.md`, *Propuesto*, sin commit): CC con cuentas
  propias por proveedor, sale todo lo de Agenttia (rama `stage`, environment `staging` de Railway, PLATFORM-60), el runtime
  deja `agent.agenttia.me` (webhooks de WasenderAPI por agente, después del 29/11). Por decidir: Cloudflare, Railway e historial del repo.
- **Supabase hecho (08/11):** CC: Conversion / `cc-prod` (`ljmtpuoooxucdubjbeox`) y Conversion-stage / `cc-staging`
  (`tbfaoyoqntumikrulspt`). Agenttia: Agenttia / `agenttia-prod` (pendiente) y Agenttia-stage / `agenttia-staging` (`gbkjpnteijduqsvzsnns`).
- **09/11:** repo de Agenttia en `Alephart-Co`, clonado en `~/Projects/agenttic/agenttia`, con la antigua `stage` de CC; rama
  principal `main`. El ruleset de `main` (PR obligatorio, 0 aprobaciones) se guardó pero **no se aplica**: repo privado en Free.
- Docs de CC al día (sin commit): `ENVIRONMENTS.md`, `AGENTS.md`, `README.md`, `.claude/agents/{database,runtime}-agent.md`.
  **`pnpm supabase:link:stg` vinculaba el staging de Agenttia**; ahora vincula `cc-staging`.

## 07/11 — 3.1 de CC cerrado y orden nuevo de trabajo

- **REQUEST-10 (EMA) a Done:** ya estaba resuelto y no bloquea. El congelado del 23–28/11 queda como alerta.
- **Orden de Juan Carlos:** 3.1 staging → 3.1 producción → separar CC y Agenttia → repo, staging y workspace de Agenttia →
  fase 4 (E2B, con alternativas de costo) → E1. Ver "Siguiente".
- **3.1 en staging (PLATFORM-74, PRs #268 y #269 de `conversion-platform`):** CI también en push a `cc-stage` y `master`, con grupo de
  concurrencia por rama + commit para que el *fast-forward* de `cc-stage` no cancele el CI de `master`. `cc-agent` conectado a
  `cc-stage` con *Wait for CI*. Probado: verde despliega; rojo queda *SKIPPED* ("CI failed"); el revert queda *SKIPPED* por
  "No changes to watched files", lo esperado porque el código volvió a ser el que ya corría.
- **3.1 en producción (PLATFORM-75, PR #270 y release #271 → `5bd6af7`):** el servicio `agent` usaba Config as Code y el dashboard
  bloqueaba sus settings. Salida: quitar el config path, poner `RAILWAY_DOCKERFILE_PATH=apps/agent/Dockerfile`, desplegar y recién
  ahí fijar start, healthcheck y reinicio. Se borró `apps/agent/railway.toml`; `audit-railway-vars.mjs` compara ahora `cc-agent`
  contra producción. ADR 039 en el repo. Primer deploy desde GitHub en verde; el commit se ve en el deployment de Railway.
  `cc-stage` quedó al día con `master` y no volvió a desplegar (sin cambios de código).
- **Hallazgos:** (1) el `git add -A` de las instrucciones metió `.vscode/settings.json` en `cc-stage` y `master`; desde entonces,
  `git apply --index` sin `-A`. (2) Sin protección de ramas se pudo empujar directo a `cc-stage`: hace falta GitHub Pro en `alephart`.
  (3) El CI corre en el PR y otra vez en el push: *Wait for CI* solo mira los checks del commit empujado.
- **Vault:** nota nueva [[separacion-cc-agenttia]] para la sesión del 08/11; diagramas al 07/11.

## 06/11 — revisión de etapas, piezas de ECC y diagramas

- **Pruebas de 1A:** pasos 1–5 cumplidos (02/11, issue #24, PRs #25 y #26); **costo USD 4,86** (paso 6, leído el 06/11). Los commits del vault con el
  resultado estaban en `factory-12/skills-cortas` pero no en `master` (el PR #6 se fusionó antes): van en un PR nuevo de esa rama.
- **3.1 de CC (Railway + REQUEST-9): sin empezar.** REQUEST-9 sigue en Backlog (sin cambios desde el 08/10); en el repo no hay
  `.railway/railway.ts`, `apps/agent/railway.toml` sigue en uso y el CI solo corre en PRs (*Wait for CI* necesita CI en push a `master` y
  `cc-stage`). La meta de staging del 7/11 queda vencida; la fecha dura es el **2026-12-01** y CC está congelado del 23 al 28/11.
- **4.1 E2B: sin empezar, código listo.** `factory-server` ya trae `@mastra/e2b` y lo usa con `E2B_API_KEY`. Falta la cuenta, la llave en
  Railway, un recorrido y verificar que el agente no ve los secretos del servidor y que los commits salen con la identidad del bot.
  Ojo: en Hobby las sesiones de E2B duran máximo 1 h.
- **4.1b respaldo: sin empezar** (decisión del 27/10). `deploy/backup.sh` es del Droplet: adaptarlo a un cron en Railway hacia R2 con prueba
  de restauración, o pasar el workspace a Pro.
- **Piezas de ECC (`affaan-m/ecc`) y equipo rojo, orden acordado:** E1 escáneres en CI (por el flujo de CC) → A carril express → E2 escenarios
  de ataque → C listas por stack → B disciplina en el build → E3 agente atacante (después de E2B) → D ciclo de aprendizaje.
- Diagramas del proceso, el avance, A–D y seguridad: [[diagramas-fabrica]] (Mermaid) y lienzo en Claude Design.

## 02/11 (22:30–23:00) — recorrido de prueba de la 1A en `factory-sandbox`

- Issue #24 (`parseCOP` con apóstrofo de millones) → triage → respuesta humana → plan v1 → revisión del plan con Opus 5.5 (APROBAR) → build
  (PR #25) → review approve → commit roto → re-review *request changes* → el builder corrige → re-review approve (1 ronda) → merge con *squash*.
  PR #26 de una persona: review de GitHub y "PR humano: no aplica". El proceso se comportó igual que antes con nuestras skills.
- Salidas dentro del presupuesto salvo el plan (1.009 / 900). Tabla, hallazgos y lo pendiente en [[costo-por-item-2026-11-02]].
- Costo (leído el 06/11): **USD 4,86** el 03/11 UTC en el workspace `factory` (Sonnet 3,12 · Opus 1,72 · Haiku 0,02).

## 02/11 (noche) — FACTORY-12, prioridad 1A

- Analizadas `factory-review` y `factory-rereview` de Mastra 0.24 contra su código: el servidor solo exige la primera línea `Verdict:`,
  `Reviewed head:` (lo lee `factory-verdict`), `factory_review_source` y `factory_record_review_verdict`. Todo lo demás es instrucción.
- Decidido con Juan Carlos punto por punto (detalle en [[costo-por-item-2026-11-02]]): reviews propias y cortas (1.0, con `references/publish.md`
  al final); triage, plan y plan-review **sin recortar**, solo con presupuesto de largo; **las cinco en inglés** con copia en español en
  `docs/skills-es/`; publicación como Mastra; sin informe de pruebas aparte ni PRs de seguimiento; presupuestos holgados.
- **Corrección:** un primer borrador (misma noche) daba como "hueco" que los PRs de personas quedaban en *pending*. No lo es:
  `factory-verdict` los excluye a propósito (24/10, PR #13).
- Paridad con el proceso comprobada paso a paso (tabla en [[costo-por-item-2026-11-02]]). Al revisarla se agregaron: referencia del PR y
  checkout desde los argumentos, head anterior de la tarjeta en la re-review, la línea "el merge es humano" y el bloque `Factory Session`.
- Índice de categorías: condicional (Mastra lo hace obligatorio); se puede volver obligatorio. Documentado.
- **Autodeploy de Railway: apagado** (quedó así en FACTORY-11; confirmado por Juan Carlos el 02/11). El merge no despliega solo.
- **Mastra 0.25–0.26 (adelanto del changelog, `mastracode/factory/CHANGELOG.md`; 0.26.0 salió el 30/10):** en 0.26, planificar y construir
  corren en una sola sesión `work`: revisar si rompe la guardia `role="plan"` de `factory-plan` y `factory-plan-review` **antes de actualizar**.
  Las skills pueden vivir en `src/mastra/factory-skills/` (gana sobre `public/`; `skills:test` lo detecta). Para decidir: reglas de límite
  entre repositorios en las skills (0.25, candidata); la review de Mastra edita su veredicto anterior (0.25; choca con `factory-verdict`, que
  ignora comentarios editados); triage con tabla y etiquetas `severity:*` (0.25; nuestro triage no pone etiquetas). En 0.27-alfa los admins
  podrán editar skills desde la UI: taparía las del repo sin aviso.
- Falta: fusionar el PR #12, desplegar con *Deploy Latest Commit* y el plan de pruebas.

## 02/11 — bloque 2 cerrado: request changes en vivo y tope de rondas con persona

- **Costos medidos (cierre de la fase 3):** Railway USD 5/mes fijos (se queda: decisión E confirmada); Anthropic ~USD 6–7 por ítem en el camino feliz,
  con 97,6% de caché. Detalle y plan de reducción en [[costo-por-item-2026-11-02]]. Túnel de Cloudflare borrado; llave sin uso de WorkOS expirada.

- **Hallazgo de seguridad (02/11, tarde):** el servicio `factory` arrancaba **sin** `railway-start.sh` desde el montaje (27–28/10): el *Custom start command*
  no estaba puesto y, con `RAILWAY_RUN_UID=0`, el servidor y los agentes de la sandbox corrieron como **root** (también en los recorridos del #19 y el #21).
  Se vio porque el log no mostraba `[wait-for-postgres]` tras desplegar el PR #10. Corregido: comando de arranque puesto, procesos como `node`
  (verificado por `/proc`), `chown -R node:node /data` desde SSH (`find /data ! -user node` → 0). `factory-server` PR #11: `chown -R` en cada arranque y
  verificación en el runbook. *Deploy Latest Commit* está en `Cmd + K`; confirmar que el autodeploy quedó apagado (*Settings → Source*). **Hecho: apagado** (FACTORY-11; confirmado el 02/11).

- **Skills del 30/10** (`factory-server` PR #8) fusionadas; el merge **desplegó solo** porque el autodeploy de Railway estaba encendido (ver Siguiente 1).
  *Auto-approve tools* siguió activo tras ese deploy.
- **Issue #21** (`parseCOP` con punto decimal y escala): triage ejecutó código esta vez; decisión de Juan Carlos en comentario nuevo (con escala: punto + 1–2 o
  4+ dígitos es decimal, 3 dígitos sigue siendo miles; sin escala nada cambia); plan v1 → APROBAR (Opus 5.5) citando la decisión "sin editar" y
  detectando la edición del triage (las skills nuevas funcionan) → PR #22.
- **Request changes en vivo (PR #22):** commit roto a propósito → re-review `request changes` → `factory-verdict` rojo en 10 s → el builder corrigió solo
  → re-review `approve` → verde "1 ronda". El workflow lee bien el formato del bot de producción.
- **Las 2 rondas no se pueden provocar en vivo:** el builder revirtió el segundo commit roto 4 s después del push, antes de cualquier review.
  **Hallazgo:** el builder reacciona a cualquier push ajeno en su rama y **revierte commits de personas** sin preguntar (esta vez con razón, citando la decisión del issue).
- **Decisión de Juan Carlos (opción B, PR #23 de `factory-sandbox`):** desde 2 rondas el *approve* de la Factory no basta; hace falta una review *Approve*
  de una persona con `write`/`admin` sobre el mismo head. Antes el "escalar a una persona" duraba solo hasta el siguiente *approve*. Nuevo disparador
  `pull_request_review` (corre la versión del PR; aceptable porque la App no tiene *Workflows*). Si no se puede verificar el permiso, queda *pending*.
- La review de la Factory sobre el PR #23 (humano) pidió cambios con razón: faltaba la prueba (`AGENTS.md`). Se agregó `test/factory-verdict.test.js`
  (ejecuta el script del workflow con la API simulada; con el workflow anterior fallan las 4 del tope). Después: merge del #23 y *Update branch* (merge, no rebase)
  del #22 → re-review sola → verde con el workflow nuevo → *squash* a `main`. `main`: 64 pruebas en verde.

## 29/10 — bloque 1 cumplido: primer recorrido en Railway

**Higiene antes del recorrido**
- *Interaction limits* activos en `factory-sandbox` ("solo colaboradores", hasta 2027-04-27). `FACTORY_BOT_LOGIN=agenttic-factory[bot]`.
  *Restart Policy* = Always y límite duro de gasto confirmados en Railway.
- `agenttic-factory-dev` desinstalada de `Alephart-Co` (no suspendida). Se reinstala al volver a desarrollo en local (por ejemplo, para el artículo).
- `factory-server`: PR #6 (`fase-3`) y PR #7 (`railway-backups`: runbook de Railway, WorkOS, *Workflows: No access*, `AGENTS.md` con Railway como servidor en uso) fusionados.

**Gate reforzado contra bots** (`factory-sandbox` PR #18, junto con el renombre del job a `publicar-estado`)
- Hueco que cerró: con `pull_request`, un PR desde una rama del repo corre su propia versión del workflow; el bot podía editar
  `factory-verdict.yml` y aprobarse. Ahora `pull_request_target` (versión de `main`; seguro porque el job no ejecuta código del PR).
- Solo un autor de tipo `User` pasa como "PR humano"; cualquier otro bot queda en rojo. Un PR del bot que toque `.github/` queda en rojo.
- Ya estaba bien: el ruleset solo acepta `factory-verdict` publicado por GitHub Actions (`integration_id` 15368).
- La App de producción tiene **Workflows: No access** (verificado): sin eso, un PR del bot podría agregar un workflow que publique el estado.
- El PR que cambia el disparador no puede evaluarse a sí mismo: se disparó una vez con un comentario (`issue_comment` corre con `main`).

**Recorrido del #19** (formatCOP con decimales sin separador de miles)
- Triage (`agenttic-factory[bot]`): dejó la decisión como pregunta, con propuesta y argumento contrario; no creó etiquetas.
- Decisiones de Juan Carlos en el issue: redondear a pesos enteros (simétrico, cero sin signo); luego, cambio sobre #16: los valores
  pequeños dan `$0` y el `TypeError` queda solo desde 1e21; descartado registrar `parseCOP` con decimales sin escala.
- Plan v1 → revisión con **Opus 5.5**: AJUSTAR con un bloqueante real (`-0.0000005` lanzaba `TypeError`). Plan v2 → APROBAR.
- Build → PR #20 (46 pruebas; 6 fallan sin el cambio) → review `approve` → `factory-verdict` verde en ~10 s → commit vacío → *pending*
  con el SHA nuevo → re-review lanzada sola por el push (~2 min) → verde → merge → Done.
- **`plan:aprobado` la pone `factory-plan-review` al APROBAR (por diseño, guía paso 4); la aprobación humana es pulsar Build.**
  En el #19 Juan Carlos la quitó y la volvió a poner a mano tras la revisión: sin efecto, la revisión ya había aprobado.

**Hallazgos para las skills** (van a la rama del punto 1 de "Siguiente")
1. `factory-plan` publica el v2 editando el comentario del v1: la revisión anterior queda citando un texto que ya no se ve en el hilo.
2. Las skills arman el hilo con `created_at`, sin `updated_at`: un comentario humano editado se atribuye a su hora original (pasó en el #19).
3. `factory-plan-review` guarda el hilo en `/tmp` con el shell y la herramienta Read no lo encuentra (2 de 2 veces; se recupera sola).
   Read y el shell de la sandbox no comparten `/tmp`.
4. "Registrar en el Intake del tracker" es ambiguo en un repo sin proyecto de Plane: hoy es un issue nuevo en el mismo repo.
- Menores: el triage no ejecutó pruebas y no vio que el #1 ya pedía "sin decimales"; puso como "fuera de alcance" un caso que entraba en el ítem.

**Regla para personas:** cada decisión en un **comentario nuevo**; no editar un comentario que ya leyó una etapa (si hay error, otro comentario que lo corrija).

**Otros**
- **Crédito de Anthropic agotado** a mitad del recorrido: se acabó el saldo prepagado de febrero (gasto del 29/10 ~USD 0,47). Recarga y
  recarga automática activadas. Hoy los agentes de CC usan OpenAI; si un producto usa Anthropic, organización propia o límite por workspace
  para que la Factory no lo deje sin saldo.
- **Commits *Unverified*:** los commits que Claude hace en la nube con el nombre de Juan Carlos van firmados con la llave de la sesión
  (`unknown_key`). Para Agenttia y CC: opción A (Claude prepara, Juan Carlos hace el commit firmado desde el Mac). No agregar esa llave a la cuenta.
- **Atribución en commits del bot:** Mastra agrega `Co-Authored-By: mastra-platform[bot]`. Decidir para Agenttia y CC.
- Commits del bot sin firma: no importa mientras el ruleset no exija firmas.

## 28/10 23:59 — fábrica creada

- *Create factory*: `Alephart-Co/factory-sandbox` (`main`), intake configurado después, cuentas personales, `anthropic/claude-sonnet-5-5`
  con llave del workspace `factory` de Anthropic (runbook-servidor 1.5).
- La sesión de usuario arranca bien en Railway: clon y checkout con la App de producción, `exit=0` (la sandbox escribe en `/data/sandboxes`).
- *Settings → Behavior* bloqueado en la fábrica nueva (404 en `/api/agent-controller/code/sessions/<id-de-la-fábrica>`): lee la sesión
  propia de la fábrica, que nace con el primer trabajo. Se habilitó tras un *Investigate* desde el intake. Queda en el runbook de Railway.

## 28/10 22:15 — dentro de la Factory

- Bucle de login (`ERR_TOO_MANY_REDIRECTS`): la `WORKOS_API_KEY` en Railway estaba **recortada**. Pista decisiva: *API Keys → Last used: Never*
  y el usuario sin sesiones, con autenticación y MFA en *succeeded*. Mastra se traga el error del canje en `/auth/callback` y reinicia el login.
- WorkOS Production quedó con: Email + Password, MFA TOTP obligatorio, registro cerrado, Initiate login URI `/auth/login`.
- Runbook del servidor (sección 1.3, rama `factory-11/railway-backups`): Redirects, métodos, MFA y el síntoma del bucle.

## 28/10 00:10 — servidor de la Factory arriba en Railway

- Servicio `factory` desplegado; `https://factory.alephart.co` responde con certificado de Railway (CNAME *DNS only*) y redirige a WorkOS. El túnel sigue (se borra al final).
- Errores de arranque y su causa (quedan en el runbook): llave de cifrado guardada con el nombre `_KEY_ID`; `ENOTFOUND` (host de `DATABASE_URL`
  escrito a mano → ahora `${{postgres.RAILWAY_PRIVATE_DOMAIN}}`); `ECONNREFUSED` (Postgres reiniciándose al mismo tiempo); `28P01` (la imagen solo lee
  `POSTGRES_PASSWORD` en el primer arranque; se alineó con `ALTER USER` desde *railway ssh*, tomando el valor de la variable).
- **Hueco:** `factory` no espera a Postgres; con la política por defecto queda caída tras ~10 reintentos. Cubierto con *Restart Policy* = Always;
  antes de la fase 4, que `railway-start.sh` espere al puerto 5432.
- **Hueco:** sin `WORKOS_*`, la Factory no falla: usa el login de la plataforma de Mastra. Verificado que redirige a WorkOS.
- `factory-server` rama `factory-11/railway-backups` (subida, sin PR): contraseña en hex, `DATABASE_URL` con referencias, comandos probados, *Restart Policy*, errores de arranque.

## 27/10 21:15 — Railway en marcha

- PRs #5 (`confianza-skills`) y #6 (`fase-3`) de `factory-server` fusionados en `master`. `setpriv` confirmado en la imagen base.
- Railway: workspace **Factory** (Hobby), proyecto **factory-agenttia**, servicio **postgres** (`pgvector/pgvector:pg18`) en verde. El primer deploy crasheó
  porque salió antes de cargar variables y volumen; con "Apply changes" quedó bien.
- **Hobby no permite crear ni programar backups** (es Pro). Decisión: sin backups en la prueba; **cron a R2 antes de la fase 4** (plan 4.1b).
- **Hueco nuevo:** WorkOS con registro abierto dejaría entrar a cualquiera (y el servidor le crea organización). Se cierra desactivando el registro y creando los usuarios a mano.
- Rama `factory-11/railway-backups` en `factory-server` (subida, sin PR): runbook con la sección de backups y WorkOS cerrado.
- **Siguiente:** servicio `factory` (sección 3, sin desplegar) → WorkOS Production (4.1) → GitHub App de producción → Anthropic → desplegar.

## 26/10 23:55 — fase 3: se prueba Railway antes del Droplet

- Paso 0 hecho: la imagen se construye en local (podman, arm64): `skills:test`, `board:test` y `build` en verde. Falta probar el **arranque** (varlock, llave PEM).
- **Revisión de E:** primero Railway, en un workspace propio de la Factory, con nuestro Dockerfile; Droplet como alternativa. Ver [[consolidacion-2026-10-23]].
- `factory-server` rama `factory-11/fase-3`: `deploy/railway-start.sh` y `docs/runbook-railway.md` (commit `51a54ff`); ruta nueva del túnel en el runbook del Droplet (`c582eaf`). Falta push.
- Túnel de Cloudflare creado ("Factory Agenttia in alephart.co"): **sobra si Railway funciona** (borrarlo).
- *Interaction limits*: en `factory-sandbox` todavía no estaba activo al 26/10 (opción "Limit to repository collaborators", 6 meses).
- **Siguiente:** push y merge de `factory-11/fase-3` y `factory-11/confianza-skills`; runbook de Railway desde la sección 1.

## 26/10 22:30 — bloque 0 en marcha

- **Hecho por Juan Carlos desde el 24/10:** `origen:plane` en `factory-sandbox`; pie de atribución quitado del PR #13; segundo recorrido feliz
  (issue #16 notación exponencial → PR #17, `factory-verdict` en verde por approve). Aún **sin probar** *request changes* ni commit tras approve.
- **0.2 hecho (falta push y PR):** `factory-server` rama `factory-11/confianza-skills` (commit `bbbdb0f`): `factory-plan` 0.6, `factory-plan-review` 0.5,
  `factory-triage` 0.5 verifican el permiso del autor o "Decisores de producto" en `AGENTS.md`. `skills:test` OK.
- **0.3 hecho (falta PR):** rama `renombrar-job-verdict` en `factory-sandbox` (subida): job → `publicar-estado`; el estado sigue siendo `factory-verdict`.
- **Pendiente del bloque 0:** *Interaction limits* (0.1, no estaba activo), SANDBOX y `destino:*` en Plane, invitar a Nicole, integrar ramas a `master` (0.6),
  sección "Decisores de producto" en el `AGENTS.md` de `factory-sandbox` cuando Nicole acepte.
- **Siguiente:** bloque 1 (fase 3), paso 0 del runbook: construir la imagen en el Mac.

## 24/10 10:00 — gate `factory-verdict` probado (camino feliz)

- Cuentas de GitHub decididas: CC se queda en `alephart` (sin transferir); fábrica y Agenttia en `Alephart-Co`. Team cuando Agenttia reciba PRs de la Factory.
  **La Factory no entra a CC** hasta tener gate que bloquee (Pro personal) y la App en *Any account*.
- `factory-sandbox` ahora es **público** (historial y comentarios auditados). Workflow `factory-verdict` (PR #13) + ruleset `main protegido`.
- Recorrido issue #14 → PR #15: merge **bloqueado** sin review y **habilitado** solo con `Verdict: approve` sobre el último head. Detalle en [[consolidacion-2026-10-23]].
- **Pendiente de probar del gate:** *request changes* (rojo y escalado a las 2 rondas) y commit nuevo tras *approve* (vuelve a *pending*). Renombrar el job a `publicar-estado`.
- Nuevo issue en el sandbox: notación exponencial en `formatCOP` (hallazgo del PR #15).
- **Decisión B tomada (24/10 tarde):** Plane decide el qué y el si; GitHub el cómo. Labels `destino:factory|persona|decision` (Plane) y `origen:plane` (GitHub);
  skills `plane-to-factory` y `factory-to-plane` en el kit (prioridad baja: primero la línea en la DoD); proyecto SANDBOX en Plane; Nicole colaboradora del repo.
  Detalle en [[consolidacion-2026-10-23]].
- **Por hacer de B:** crear SANDBOX en Plane y los labels `destino:*` (por proyecto); `origen:plane` en `factory-sandbox`; invitar a Nicole; línea nueva en la DoD.
- **Decisión D tomada:** Railway con autodeploy + *Wait for CI*, en un solo ítem de CC junto con REQUEST-9 (vence 2026-12-01). Por el flujo de CC.
- **DoD v0.3:** línea de "Para registrar en el Intake".
- **Requisito de seguridad nuevo:** las skills solo cuentan comentarios de autores con permiso (Mastra ya filtra los disparadores; nuestras skills leen todo el hilo).
  Pendiente: *Interaction limits* en `factory-sandbox` (al 26/10 **no** estaba activo). Nicole se invita por email con rol *Triage*.
- **Decisión C tomada:** Sentry Developer solo en `apps/agent`, una organización por producto, región US, sin contenido de conversaciones, alertas mínimas;
  al Intake con la skill `sentry-to-plane` (Gmail + MCP de Sentry, con OK). Ítem de CC después de D/REQUEST-9.
- **Las cinco decisiones (A–E) quedaron cerradas.** **Plan desde el 24/10:** [[plan-fabrica-2026-10-24]] (bloques 0–5, dependencias, fechas y criterios de salida). Siguiente: bloque 0.

## 23/10 23:05 — consolidación de investigaciones (este chat sigue con la decisión A)

- Nota nueva: [[consolidacion-2026-10-23]]. La arquitectura se mantiene; quedan cinco decisiones (A gate de merge, B Plane ↔ GitHub
  con ambos workspaces en Free, C Sentry, D Railway fuera del gate, E infraestructura confirmada con E2B como gate duro).
- **En curso: A.** Check obligatorio `factory-verdict` + que los checks bloqueen (depende del plan de GitHub de cada producto).

## 23/10 22:55 — FACTORY-11 fase 3: despliegue escrito, falta montar el servidor (chat nuevo)

**Dónde quedó:**
- `factory-server` **ya está en GitHub** (`Alephart-Co/factory-server`): `master` con mejoras de prioridad alta (PR #1),
  `dependences-control` (PR #3) y `AGENTS.md` (PR #4). Rama **`factory-11/fase-3`** subida, 2 commits, **sin PR**:
  `deploy/` (Dockerfile, Compose de producción, plantillas `.env` y `app.env`, `backup.sh`) y `docs/runbook-servidor.md`
  (de crear el Droplet a ver Done, con casillas).
- Vault: `factory-11/fase-2` y `docs/agents-md` siguen sin integrar a `master`; esta nota va en `factory-11/fase-3` (sale de `docs/agents-md`).

**Decisiones del 23/10** (detalle en [[factory-server]], sección "Fase 3"):
- **Postgres en el Droplet**, no Supabase. Supabase serviría (pgvector), pero con conexión directa o *Session pooler* (Mastra usa
  *advisory locks*), org propia y plan Pro; se descarta por costo, latencia y porque es estado de la Factory, no de un producto.
- **Sin Redis:** un solo proceso, igual que en la fase 2. Se agrega con `REDIS_URL` si llegan varias réplicas.
- **Túnel con nombre:** `cloudflared` como servicio del Compose con el token del túnel; ningún puerto abierto salvo SSH.
  Sin Cloudflare Access en esta fase (WorkOS ya exige login).
- **Sandbox local en la fase 3**, solo `factory-sandbox`. E2B (ya soportado con `E2B_API_KEY`, sin cambiar código) **antes de
  instalar la App en cualquier repo de producto**, no "al salir a prod".
- **La App de `Alephart-Co` no obliga a mudar productos:** con *Any account* se instala en la cuenta de CC o Agenttia (fase 4).
  Principio de entrega intacto.
- **Parches del SO** con `unattended-upgrades` (reinicio automático 04:30 Bogotá) y actualización mensual de imágenes.
- **NVIDIA Inception y DigitalOcean Hatch:** revisados, no se aplica por ahora (no descartado). Hatch no cubre Anthropic ni GPU;
  los dos excluyen consultoras y estudios de desarrollo: si se aplica, como empresa de producto (Agenttia, CC).

**Siguiente:**
1. Paso 0 del runbook en el Mac: `docker compose -f deploy/docker-compose.prod.yml build app` (la imagen **no se ha probado**).
   Confirmar al arrancar que `varlock` toma el entorno del contenedor y que la llave PEM llega bien desde `app.env`.
2. PR de `factory-11/fase-3` en `factory-server` y merge.
3. Runbook, secciones 1–6: Droplet, túnel, WorkOS *Production*, GitHub App de producción, workspace `factory` de Anthropic,
   respaldo y recorrido hasta Done.
4. Integrar el vault a `master` (`factory-11/fase-2` → `docs/agents-md` → `factory-11/fase-3`).

**Pendientes chicos (sin cambios):** etiquetas `status:*` en `factory-sandbox`, issue "formatCOP no valida el tipo" (sirve como
issue del recorrido de prueba), cerrar el túnel temporal.

## 23/10 12:10 — traspaso a la fase 3 de FACTORY-11 (chat nuevo)

**Dónde quedó:** fases 1 y 2 cerradas. Dos recorridos completos en `factory-sandbox` (#2 `parseCOP`, PR #11; #3 README, PR #12),
el segundo ya con las mejoras de prioridad alta. Skills de la fábrica en v0.4/v0.5. Guía de operación y requisitos en
`factory-server/docs/factory-skills.md`. Conclusiones en [[06-factory-primer-recorrido]].

**Estado de los repos (todo local, sin subir):**
- `factory-server`: ramas `factory-11/skills-fase-2` → `factory-11/mejoras-alta` (HEAD `46dc0c5`). **Sin remoto**: hay que crear
  `alephart-co/factory-server` (privado) y subirlo.
- `software-factory` (vault): rama `factory-11/fase-2` sin integrar a `master` (se integra con fast-forward).

**Fase 3 — objetivo** (ver [[factory-server]]): Droplet dedicado en DigitalOcean (8 GB / 4 vCPU), Docker Compose (Postgres+pgvector,
Redis), túnel fijo de Cloudflare a `factory.alephart.co`, WorkOS *Production*, respaldos diarios de Postgres, y el mismo flujo
de `factory-sandbox` hasta Done en el servidor. Requisitos que salieron de la fase 2 y aplican en el servidor:
- `MASTRACODE_PUBLIC_URL=https://factory.alephart.co` (sin ella ninguna review publica veredicto).
- Webhook de la GitHub App a `https://factory.alephart.co/web/github/webhook` (ruta exacta); si hay Cloudflare Access, dejar pasar solo esa ruta.
- *Auto-approve plans* apagado; *Auto-approve tools* se apaga con cada reinicio.
- Etiquetas `plan:aprobado`, `status:auto-approved`, `status:changes-requested` en cada repo.
- **Aislamiento real** de la sandbox (E2B o usuario del sistema dedicado): hoy solo tiene HOME propio. Requisito antes de productos.
- GitHub App de producción (hoy `agenttic-factory-dev` es de desarrollo) y llave de Anthropic de organización con límite de gasto.
- Modelo por defecto Sonnet 5.5; revisión del plan con Opus 5.5.

**Pendientes chicos:** crear `status:auto-approved` y `status:changes-requested` en `factory-sandbox`; registrar el issue
"formatCOP no valida el tipo" (hallazgo de la review del PR #12); cerrar el túnel temporal.
**Anotado para después:** Plane ↔ GitHub (sección en [[06-factory-primer-recorrido]]). Los 3 issues urgentes de CC van por el flujo de CC, no por la Factory.

## 23/10 11:45 — mejoras de prioridad alta

- **Building exige `plan:aprobado`** (tablero Work propio) y **sandbox con HOME propio**: hechas y verificadas con el issue #3
  (Build bloqueado sin etiqueta; revisión APROBAR la puso; PR #12 con autor `agenttic-factory-dev[bot]`). `factory-server` rama
  `factory-11/mejoras-alta`. **Token de revisión separado:** bloqueado por Mastra 0.24 (mitigación de proceso documentada).
- **Siguiente:** review y merge del PR #12; subir `factory-server` a `alephart-co/factory-server`; modelo por defecto Sonnet 5.5;
  fase 3 (servidor, túnel fijo, aislamiento real). Plane ↔ GitHub queda anotado para cuando lleguemos.

## 23/10 — FACTORY-11 fase 2 cerrada; dirección Plane ↔ GitHub

- **PR #11 de factory-sandbox fusionado** tras re-review *approve* (37/37). Fase 2 cerrada; comentario en FACTORY-11.
- **Plane ↔ GitHub (propuesta, sin módulo propio):** Plane Inbox como entrada y aceptación → etiqueta `github` → la integración nativa de
  Plane crea el issue → la Factory lo toma. Comentarios bidireccionales = bitácora en Plane. Pendientes de Intake al cierre con
  Claude Code + MCP (`intake create`). Detalle y lo que hay que validar en [[06-factory-primer-recorrido]].
- **Siguiente:** spike Plane ↔ GitHub (plan Pro, una org por workspace, atribución de comentarios); mejoras de prioridad alta;
  subir `factory-server` a `alephart-co/factory-server`; fase 3.

## 22/10 23:15 — FACTORY-11 fase 2: recorrido completo con nuestras skills

- `factory-sandbox` #2 (`parseCOP`) llegó de triage a re-review **aprobada** con las skills de la fábrica (v0.4, `factory-server`
  rama `factory-11/skills-fase-2`, 5 commits, sin remoto todavía). Falta: decidir "1,000 mil" y **merge del PR #11**.
- La prueba sacó 9 defectos (2 de seguridad de proceso: una sesión de usuario aprobó en nombre de una persona; el builder construyó un
  plan viejo). Todos corregidos o documentados. Conclusiones, modelos y mejoras en [[06-factory-primer-recorrido]].
- Webhooks en local con `cloudflared tunnel --url http://localhost:4111` (URL temporal). `.env` con `MASTRACODE_PUBLIC_URL=http://localhost:4111`.
- **Siguiente:** las 3 mejoras de prioridad alta (Build exige APROBAR, aislar la sandbox, token de revisión), modelo por defecto
  Sonnet 5.5, más issues para medir, y subir `factory-server` a `alephart-co/factory-server`. Después, fase 3 (servidor).

## 22/10 — FACTORY-11 fase 2: skills escritas, falta probarlas

- En `factory-server` (sin commit todavía): `factory-triage`, `factory-plan` (+ plantilla), `factory-plan-review` (nueva) y
  `factory-review`/`factory-rereview` generadas con `npm run skills:build`. Verificado con el código de Mastra que el servidor las sirve
  (`npm run skills:list`) y que `tsc` pasa. Detalle y hallazgos en [[factory-server]]; uso en `factory-server/docs/factory-skills.md`.
- **Cambio de diseño:** sin subagentes en la Factory, el plan-reviewer corre en una **sesión nueva** antes de pulsar Build.
- **Siguiente:** commit en `factory-server`; reiniciar `pnpm dev`; *Auto-approve plans* apagado; recorrer un issue nuevo de
  `factory-sandbox` con las skills nuevas. Sigue pendiente lo de la fase 1 (merge del PR #10, cerrar #9) y los webhooks (túnel o fase 3).

## 22/10 08:30 — FACTORY-11: fase 1 casi cerrada, sigue la fase 2

- Issue #9 de `factory-sandbox` recorrido en la Factory local: triage, plan, build (PR #10) y revisión lanzada a mano
  (aprobó, pero no publicó el veredicto: sin webhooks no hay tarjeta de Review). Falta: merge del PR #10, cerrar #9, ver Done.
- Lecciones en [[factory-server]]: WorkOS obligatorio, llave de Anthropic en workspace, webhooks necesarios para Review.
- **Siguiente: fase 2.** Nuestras skills en `factory-server/src/mastra/public/factory-skills/`: triage con aprobación
  humana y sin crear etiquetas, plan con nuestra plantilla, plan-reviewer independiente, review con reglas del repo.
  Requiere conectar la carpeta `~/Projects/agenttic/factory-server` en la sesión.
- Aparte: webhooks en local (túnel temporal) o esperar a la fase 3 (servidor en `factory.alephart.co`).

## 22/10 00:20 — dónde quedó FACTORY-11 (fase 1, local)

- `factory-server` corre en local (`pnpm dev`, `localhost:4111`) con WorkOS Staging, GitHub App `agenttic-factory-dev`
  en `alephart-co` y Haiku 5.5 (llave del workspace `factory-dev` de Anthropic). El triage y el plan del issue #6 funcionaron.
- El #6 se enredó: hubo merge manual antes de Review (PR #7) y luego un revert (PR #8). `main` tiene el revert, así que el bug sigue.
- **Para retomar:** tarjeta #6 a Canceled; cerrar el issue #6 y borrar la rama `factory/issue-6`; crear el issue nuevo (será el #9);
  recorrerlo esperando entre etapas (en local sin webhooks la sincronización tarda 1–5 min) y hacer el merge solo después del Review.
- Lección: en local, no tocar GitHub a mano mientras la tarjeta avanza.

## 21/10 — al retomar (pausa del 13 al 20/10)

- **CC:** canal de EMA en producción. Para el Go de IMEC se agregó `request_advisor` (aviso a un asesor sin pausar al agente),
  con ADR 038 y suite de ORIANA v2 probada con el arnés (PR #239, en `cc-stage`; `cc-stage` va 9 commits adelante de `master`).
  **Ojo:** el número 038 ya lo tomó `request_advisor`; el ADR de conocimiento pasa a **039** y el ADR 034 sigue diciendo "ver ADR 036".
- **Fábrica:** FACTORY-1 Done; FACTORY-2 y 3 en Review & QA; FACTORY-10 (Mastra) decidido: nuestras piezas + Mastra como motor y UI,
  en repo nuevo y servidor propio; local solo para desarrollo (ver [[05-mastra-factory-prueba]]). Sigue FACTORY-11.

## 11/10 — lo que avanzó (Claude Code, cotejado en GitHub y Plane)

- **PLATFORM-62 Done:** cc-staging completo (portal y agenda sin workers.dev, Access solo en el admin, desvío de correos con `EMAIL_REDIRECT_TO`,
  seed y humo de agenda). **Suites v2** de Buitrago y Urea con agendamiento, **aprobadas por Nicole** (AGENT-44) y con línea base v2.
- **PLATFORM-63 Done:** **CI** en cada PR (type-check, lint, pruebas) y **tag + GitHub Release automáticos** cuando los 3 Workers quedan en verde.
  Verificado en el release real v0.13.2. Límites: el CI avisa pero no bloquea (plan gratuito); Railway (agent) no entra en el gate. PLATFORM-65 descartado.
- **Releases:** 0.13.1 (agenda BOOKING-7/8 + PLATFORM-62) y 0.13.2 (CI y releases). REQUEST-8 cerrado.
- **BOOKING-5, 7 y 10 Done.** BOOKING-10 es el **primer ítem con estimación Fibonacci** (1 punto, abierto y cerrado en 12 minutos: carril express).
- **ADR 036 (cc-staging, ramas y acceso) y ADR 037 (CI y releases)** escritos (PR #238, en `cc-stage`; falta subir a master).
- **Nuevo e importante para la fábrica:** PLATFORM-64, promover un agente probado en cc-staging a producción con todo su setup y sin datos de prueba.

**Desvíos de proceso detectados en el cotejo del 11/10:**
1. **Numeración de ADR en conflicto:** el ADR 034 dice "Reemplazado (ver ADR 036, pendiente)", pero el 036 ahora es cc-staging.
   El ADR de conocimiento pasa a ser **ADR 038** y hay que corregir la línea del 034.
2. **Hallazgos fuera de la puerta única:** AGENT-44/45, BOOKING-5 a 10 y PLATFORM-63 a 65 se crearon directo en los proyectos de módulo, sin pasar por Request.
   El 09/10 los hallazgos sí iban a Request. Hay que decidir la regla (ver decisiones abiertas). REQUEST-19 "prueba" es basura.
3. **Estimaciones:** solo BOOKING-10 tiene puntos; los demás ítems nuevos no.
4. **Cierres sin línea de esfuerzo** ni formato DoD (las horas siguen pendientes).
5. **Puntos 4–6 del cotejo del 10/10:** runbook marcado como ejecutado en `cc-stage` (falta master); plan v2.2 sigue fuera del repo;
   el registro del humo no aparece. CODEOWNERS de suites y `plan-reviewer-agent` siguen sin estar en el repo.

## Caso 1 — estado al 10/10

| Ítem | Estado en Plane | Para cerrar |
|---|---|---|
| PLATFORM-59 — staging de CC | **Done** (10/10 16:26). Etapa B separada en **PLATFORM-62** (In Progress) | — |
| AGENT-38 — precios del catálogo | Review & QA. Código, migración y sync en prod; tool apagada | Go del cliente → habilitar la tool en ORIANA, prueba en prod, `PRICES_SCHEDULE_ENABLED=true` en imec-scraper |
| AGENT-37 — prompt de ORIANA | Review & QA | Prompt final en ORIANA de prod **y versionado** (el probado difiere del de `docs/tasks/agent-37-oriana-prompt-precios.md`) |
| REQUEST-1 | Backlog (desalineado) | Con 37 y 38 en Done + comentario en el padre |
| REQUEST-8 | **Done** (11/10) | Cerrado con PLATFORM-59 y 62; PLATFORM-60 sigue aparte |
| REQUEST-3 | **Done** (10/10 19:07) | — |

## Cotejo de la salida a prod contra la DoD v0.2 (10/10)

**Cumple:** migración antes del merge; merge commit; deploy de runtime y Workers; RLS verificada; sync de precios en prod;
etapa B separada en su propio ítem (sin "parciales"); release y CHANGELOG (0.13.0); tool apagada hasta validar con el cliente.

**Resuelto el 10/10 (registrado en PLATFORM-59):**
1. ~~Rol temporal `cc_staging_export` en prod~~: **borrado** (confirmado por Juan Carlos).
2. ~~G7~~: **confirmado**, los REVISAR son variación del modelo.
3. ~~Cifra del Suero Hydra~~: **corregida** en el conocimiento de staging y prod.
8. ~~Cierres sueltos~~: AGENT-28, PORTAL-14 y PLATFORM-48 a **Done** (evidencia: `d135dbc`, `f785d59`); PLATFORM-50 **cancelado** (obsoleto por la decisión del 04/10); REQUEST-3 a **Done**.

**Lo revisa Juan Carlos (con Claude Code):**
4. Runbook en master desactualizado: dice "EN PAUSA" con todas las casillas sin marcar; debería decir EJECUTADO 10/10.
5. Humo: el cierre no menciona `/health` ni la prueba de un agente de prod "igual que antes".
6. Plan v2.2 de PLATFORM-59 sigue sin estar en el repo.

**Decidido:**
7. Prompts: **no se versionan por ahora**. Versionarlos bien es una herramienta del admin por cliente (candidato a Request más adelante).
   Mientras tanto, el texto final del prompt se pega en el comentario de cierre del ítem (DoD v0.2).

**Pendiente:** formato DoD con línea de esfuerzo humano y puntos (horas de Juan Carlos y Nicole por etapa).

**Límites conocidos que salen con el release:** escenario 4 (equipo ambiguo) → REQUEST-12, aceptado por el cliente; formato del precio → REQUEST-13.

## Request: cola por triar

- **En Intake (sin triar):** REQUEST-2, 4, 5, 6 y 7 (n8n en el repo, conocimiento editable 4+5, alertas de sync, handoff que apaga la conversación). REQUEST-3 Done.
- **En Backlog, registrados durante el caso 1:** REQUEST-9 (Railway retira Config as Code el 2026-12-01, **alta**),
  10 (EMA no usa los textos exactos, **alta**), 11 (5 casos de la línea base), 12 (ambigüedad en `get_catalog_price`),
  13 (formato del precio), 14 (token de ingesta por cliente), 15 (WhatsApp de prueba en cc-staging), 16 (reranker y `/shadow`),
  17 (verificar cifras antes de enviar, **alta**), 18 (política de envíos de IMEC).
- **Creados directo en módulos el 11/10 (sin triar por Request):** AGENT-45 (flujo de descuentos), BOOKING-6 (Google "app no verificada"),
  BOOKING-8 (invitación de Google a cualquier correo), BOOKING-9 (festivos), PLATFORM-64 (promoción staging → prod).

## Piezas del harness ya en uso

| Pieza | Dónde |
|---|---|
| Puerta única de entrada | Plane → proyecto **Request** (Intake) |
| Plantillas intake v0.4, triage v0.4, DoD v0.2, runbook de salida, comentario por fase, asistente de intake | `04-plantillas/` |
| Guía para producto (Nicole) | Página en Plane (Request) |
| Etiquetas `linea:*`, `causa:*` | Plane → Agent y PLATFORM (son por proyecto) |
| Subagentes builder | repo `.claude/agents/`: runtime, database, admin, portal, portal-design, booking, calendar |
| Agente de Review | repo `.claude/agents/reviewer-agent.md`. Primer bloqueante real en AGENT-38 |
| Agente de Planning | v0.2, en `04-plantillas/agentes/plan-reviewer-agent.md`. Calibración 2 hecha (PLATFORM-59). Falta llevarlo al repo |
| **Entorno previo a prod** | `cc-staging` (nuevo). Flujo `feature → cc-stage → master` |
| **Suite de regresión por agente** | `apps/agent/scripts/regression/` (ORIANA, DIEGO, UREA, suites v1). Arnés `run.ts`, `compare.ts`, `ab.ts` |
| **Regla de A/B fijada antes de correr** | `docs/tasks/platform-59-results/ab-regla.md` |
| **Runbook de salida a prod** | `docs/tasks/platform-59-salida-a-prod.md` (candidato a plantilla) |
| **CI** (11/10) | type-check, lint y pruebas en cada PR; tag y Release automáticos tras el deploy en verde (ADR 037, `docs/VERSIONING.md`) |
| **Suites v2 aprobadas por producto** | Buitrago y Urea con agendamiento (AGENT-44) |

## Decisiones abiertas

- ~~Retro del caso 1~~ **Decidido el 10/10:** holdout en punto medio (suite visible con CODEOWNERS + set holdout fuera del repo); Fibonacci al triar y horas humanas al cerrar; gate de regresión 3 + 10 corridas. Ya en [[definition-of-done]] v0.2 y [[triage]] v0.4.
- **Modelo de conocimiento:** **ADR 038** (reemplaza al 034; el número 036 lo tomó cc-staging), prerequisito de REQUEST-4 y 5. Mientras tanto, puente manual.
- **Puerta única vs. hallazgos en caliente:** ¿un hallazgo que aparece mientras se construye entra por Request o se crea directo en el módulo con enlace al ítem padre y se tría en el lote semanal?
- **PLATFORM-64** (promoción de agentes staging → prod) es la pieza que convierte cc-staging en la línea de onboarding de agentes: candidato a caso 2.
- **Agenttia (PLATFORM-60, To Do):** tag `agenttia-v2-base`, repo propio, entornos heredados. Después de que los precios estén en prod.
  Regla del puente: los fixes van de CC a Agenttia, nunca al revés.

## Reglas del flujo

- **El plan aprobado vive en el repo**, en `docs/tasks/<ítem>-plan.md` junto a su brief, y se enlaza en Plane.
  ⚠ PLATFORM-59 no lo cumple: la v2.2 solo está en el vault (`03-modelo/calibracion/platform-59-plan-v2.2.md`).
- **El vault guarda conocimiento de la fábrica**, no artefactos del producto. La excepción es el material de calibración.
- **Antes de escribir un archivo en el repo**, verificar si ya existe y su estado en git.
- **Regresión antes de habilitar:** todo cambio en el runtime se valida contra la suite de los agentes en producción,
  con línea base tomada **antes** del cambio y regla de decisión escrita **antes** de ver resultados.
- **Nada en prod sin OK explícito**, paso por paso (runbook).

## Decisiones del 12/10

- **Estructura:** `software-factory` (molde) + productos (`conversion-platform`, `agenttia`) como instancias. Ver [[fabrica-y-productos]].
- **Principio de entrega:** cada producto debe poder entregarse y operarse **sin la fábrica y sin ajustes**: se copia, no se enlaza;
  cuentas e infraestructura propias por producto; el repo se explica solo; nada en el repo apunta al vault.
- **Caso 2 = PLATFORM-60** (crear `software-factory` + arrancar Agenttia instalando el molde). **Caso 3 = PLATFORM-64** (promoción staging → prod).
- **ADR de conocimiento = 038** (el 036 lo tomó cc-staging).

## Acceso a Plane (12/10)

| Conector | Workspace (slug) | Cómo | Proyectos |
|---|---|---|---|
| `Plane_So` | `conversion-chat` | OAuth (claude.ai) | Request, Agent, Platform, Portal, Booking, Marketing |
| `plane-agenttia` | `agenttia` | stdio local en Claude Desktop (`uvx plane-mcp-server`, PAT) | Inbox, Platform, Agent, Marketing |

- **Regla:** antes de cualquier escritura, verificar el workspace con `workspace retrieve`.
- **Ojo con los identificadores repetidos:** ambos workspaces tienen `PLATFORM`, `AGENT` y `MARKETING`.
  En notas y comentarios que crucen workspaces, escribir el prefijo: **CC PLATFORM-60** / **AG PLATFORM-1**.
- Agenttia ya tiene **INBOX** como puerta de entrada (equivalente a Request de CC).

## Backlog de la fábrica — Plane `agenttia` → proyecto **FACTORY** (creado el 12/10)

Estimación Fibonacci activa; estados Backlog → Todo → In Progress → Review & QA → Done / Cancelled.

| Ítem | Qué | Pts | Prioridad |
|---|---|---|---|
| FACTORY-1 | Kit `software-factory` con el vault adentro (CC PLATFORM-60 parte A) — **Done** (repo `alephart/software-factory`) | 5 | alta |
| FACTORY-2 | Agentes base versionados en `kit/agents` — **Review & QA** (falta instalar en CC) | 3 | alta |
| FACTORY-3 | CI modelo y arnés genérico en `kit/ci` y `kit/harness` v0.1, con `install.sh` — **Review & QA** (se prueba al instalar en Agenttia) | 5 | media |
| FACTORY-4 | Holdout: CODEOWNERS de suites + set holdout fuera del repo | 3 | media |
| FACTORY-5 | Regla de puerta única para hallazgos en caliente — **Done** | 1 | alta |
| FACTORY-6 | Horas del caso 1 y cierre de la retro | 1 | media |
| FACTORY-7 | Triage por lotes como ritual semanal | 2 | media |
| FACTORY-8 | Calibración 1 del `plan-reviewer-agent` | 2 | baja |
| FACTORY-9 | Artículo: estructura v2 y borrador 1–6 | 3 | baja |

## Próximos pasos de la fábrica

Reemplazado por el plan [[plan-fabrica-2026-10-24]] y por "Siguiente" en "Dónde estamos" (arriba). La lista del 12/10 queda en el historial de git.

## Cómo retomar en una conversación nueva

```
Retomamos la software factory: bajar las intervenciones humanas por ítem sobre Mastra Factory 0.24, para seguir midiendo. Lee
~/Projects/agenttic/software-factory/vault/00-estado-actual.md ("Siguiente — al 22/11" y las entradas del 21 y 22/11) y
vault/03-modelo/fase-4-e2b-y-version-de-mastra-2026-11-16.md (secciones "Automatizaciones posibles en la 0.24" y "Tiempos de los
ítems"). Conecta las carpetas software-factory y factory-server. Primero decidir si la revisión del plan se automatiza fuera de
Mastra (GitHub Action con Opus) o sigue manual. Después, en ramas y una a la vez: Auto-start runs para triage y review, y la regla
`/plan` que pasa la tarjeta a Planning; cada una probada con un issue de factory-sandbox, midiendo tiempos y costo frente al #27.
No decidas solo: trae opciones y trade-offs.
```
