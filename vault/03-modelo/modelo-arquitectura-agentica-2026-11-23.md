---
tags: [modelo, arquitectura, carriles, gobierno]
creado: 2026-11-23
actualizado: 2026-11-28
estado: en-curso
item: FACTORY-11
---

# Modelo de arquitectura agéntica frente a la SF (23/11)

Volver a [[README]] · Estado: [[00-estado-actual]] · Flujo: [[flujo-planning-a-done]] · Madurez: [[escalera-de-madurez]] ·
DORA: [[dora-cc-y-agenttia]] · Diagramas: [[diagramas-fabrica]]

> Juan Carlos diseñó un modelo propio para procesos de desarrollo con agentes: un tronco común (Entrada/triage → Definir → Construir →
> Entregar, más un ciclo Aprender), carriles por tipo de situación, agents/skills/plugins, QA, gobierno y métricas. **Se usa como marco
> para revisar la SF, encontrar huecos y decidir qué adoptar; no para copiarlo.** El análisis se hizo en un chat el 23/11 (lectura del
> vault, las skills `factory-*` de `factory-server` y los ADR 025 y 034–040 de CC; sin cambios) y se guarda aquí el 28/11.

## Estado al 28/11 (lo que cambió desde el análisis)

- **Revisión del plan:** el GitHub Action con Opus quedó **descartado** (28/11): dejaría la llave de Anthropic fuera de la Factory.
  La revisión sigue manual con Opus; la 0.24 llega a **4 intervenciones**, no a 3. Ver la entrada del 28/11 en [[00-estado-actual]].
- **Plugin `sf-operator` (opción B del punto 3):** pierde la mitad de su razón (ya no hay revisión del plan fuera de Mastra). Queda solo
  para el puente Plane/Sentry/Factory. Sigue sin decidir.
- **DORA:** decidido medir desde el 28/11 en CC y Agenttia ([[dora-cc-y-agenttia]]). Cubre la fila "Métricas" del mapa.
- **Entrada:** confirmado que la puerta única es Plane; Sentry entra a Plane, no a la Factory (decisiones B y C del 24/10, en
  [[consolidacion-2026-10-23]]).
- Las 6 preguntas abiertas del final siguen abiertas.

## 0. Cinco puntos del contexto que no coincidían con lo que hay

1. **El builder no es Claude Code headless.** Es Mastra Code (`@mastra/code-sdk` 1.15): el agente corre en el servidor y en la sandbox
   de E2B solo entra el `GH_TOKEN`.
2. **Sentry no está en CC.** La decisión C está tomada, pero `apps/agent` no tiene el SDK y el 3.2 sigue sin fecha. Sin Sentry no se
   miden los defectos escapados ni el tiempo de recuperación de DORA.
3. **Las etiquetas `destino:*` y el proyecto SANDBOX** siguen pendientes (bloque 0).
4. **El costo ya no es de USD 7.** El #27 costó ~USD 4,4 con Sonnet en la revisión del plan; con Opus (decisión del 22/11) sube a ~USD 6
   (estimado, sin medir).
5. **"Carril express" tiene dos significados en el vault.** En [[flujo-planning-a-done]] es una causa de conocimiento o datos, sin código,
   que va a curación. En ECC A y FACTORY-12 es un ítem de ≤ 2 puntos que salta la revisión del plan, y eso choca con la decisión del
   22/11 (la revisión del plan siempre la hace otro modelo).

## 1. Mapa: el modelo frente a la SF actual

| Etapa / pieza | Cubierto | A medias | Falta |
|---|---|---|---|
| **Entrada** | Intake de Plane (AG INBOX y CC REQUEST), `origen:plane`, plantilla de intake | `destino:*` pendiente; el puente Plane → issue es manual | Skills `plane-to-factory`, `factory-to-plane` y `sentry-to-plane` (bloque 5); Sentry en CC |
| **Definir** | Triage por causa raíz y puntos con ruta según causa (`factory-triage` v0.5); plan versionado en `docs/tasks/`; revisión con otro modelo; gate `plan:aprobado` | La revisión del plan se lanza a mano (se queda así, 28/11) | Etiqueta de riesgo explícita (hoy se infiere de prioridad y puntos) |
| **Construir** | Builder en E2B sin secretos del servidor; una rama por ítem; regla de confianza | Identidad del autor de los commits; `Co-Authored-By` pendiente de decisión | Disciplina de build (B) y listas por stack (C) |
| **Entregar** | `factory-verdict` (anti-bot, tope de 2 rondas con aprobación humana); merge humano; *Wait for CI* en el runtime (ADR 039); DoD con runbook y rollback | La Factory todavía no está en CC. Sin GitHub Pro en `alephart` el veredicto no puede ser obligatorio (ADR 037) | Migraciones dentro del gate; los Workers despliegan sin esperar al CI |
| **Aprender** | Lecciones y calibraciones en el vault; `skills:upstream`; versión en cada skill y en la DoD | Retros manuales | El ciclo D (último en prioridad); que las reglas nuevas lleguen a las skills de forma sistemática |
| **QA** | Arnés de regresión (kit 0.1; suites de CC); gate de regresión 3 + 10 con regla previa; holdout definido en la DoD | La review de la Factory no corre el arnés (necesitaría credenciales de staging) | Escenarios por cliente como entregable; holdout real fuera del repo (¿existe?) |
| **Gobierno** | ADR por producto; decisiones de la SF en el vault (A–E); proceso versionado; permisos por lista | Juan Carlos es dueño de todos los gates; Nicole sin rol formal (invitación *Triage* pendiente) | **Política de IA de producto**; hilo trazable de punta a punta sin pasos manuales |
| **Métricas** | Tiempo por etapa, intervenciones, costo por ítem y día, rondas; **DORA desde el 28/11** | El costo es por día y modelo, no por etapa ni por producto | Retrabajo por spec (el número de AJUSTAR sirve de indicador), hallazgos de IA aceptados o descartados, defectos escapados |
| **Plugins** | En la práctica, el "plugin del tronco" ya es `factory-server`: skills, tablero, permisos vía la App, versionado | — | Plugins por carril (prematuros) |

## 2. Carriles (hipótesis validadas el 23/11)

El selector de carril **ya existe**: es la salida del triage (causa raíz × puntos). Propuesta: no agregar otra capa y formalizar los
carriles como combinaciones de esos dos ejes.

- **¿Conocimiento o código? → válido y el más valioso para CC** (casos de precios, conocimiento y contenido de clientes). Ya está en el
  triage (`conocimiento` → curación) y en la DoD ("cambio en agente-cliente"). Huecos: la Factory solo trabaja issues de GitHub (la
  curación queda fuera), no hay versionado de prompts y **el modelo de conocimiento no está decidido** (el ADR 034 está reemplazado y
  remite a un "ADR 036 pendiente", pero el 036 trata de cc-staging: el número choca).
- **Contrato → solo en parte.** Dentro del monorepo lo cubren el typecheck y los paquetes compartidos. Los contratos reales son externos
  (webhooks de WasenderAPI, `imec-scraper` → `PRICES_INGEST_URL`). Para CC: validar un esquema en la frontera con fixtures grabados,
  como lista dentro de C, no como carril. En Agenttia sí tendría sentido (orquestador ↔ agentes).
- **Express → válido como "fix acotado"** (≤ 2 puntos, causa `codigo`, sin migración ni cambio de prompt del runtime). Falta decidir si
  salta la revisión del plan o la hace un modelo barato distinto.
- **DevOps y release → existe** (ADR 037 y 039, DoD de infraestructura, runbook de salida). Al principio la Factory prepara el PR y el
  runbook y una persona ejecuta. No sirve como piloto.
- **Producto o usuario distinto → en CC es el onboarding de un agente de cliente** (tipo `onboarding-agente` de la DoD). Es mayormente
  conocimiento.

**CC frente a Agenttia.** CC tiene clientes en producción, datos de salud, congelados y a Nicole como gate de producto; sus carriles son
conocimiento, fix acotado y onboarding. Agenttia está en pausa, sin producción, con orquestador y varios agentes; sus carriles serían
feature multisuperficie, contrato y ADR. Propuesta: definir hoy solo los de CC.

## 3. Agents, skills y plugins

- **Agents** = las sesiones de Mastra (triage, plan, build, review) más `kit/agents` (subagentes de Claude Code que se copian al producto).
- **Skills** = `factory-*` en `factory-server`: en inglés con copia en español, protegidas por `skills:test`.
- **Un plugin de Claude Code como plugin del tronco no aporta a la Factory:** Mastra 0.24 no carga plugins de Claude Code (sus skills se
  superponen por archivo en `src/mastra/public/factory-skills/`), y [[fabrica-y-productos]] ya decidió que un plugin solo puede *instalar
  copias*, nunca ser requisito para operar.
- Encaja solo en piezas que corre Claude Code: el puente Plane, Sentry y Factory.
- **Opciones:** A. nada por ahora · B. plugin `sf-operator` de uso interno con `factory-server` como fuente · C. decidirlo con la 0.29.
- Las listas por stack (C de ECC) van como `references/` condicionales de `factory-review`, con el mecanismo de categorías que ya existe.

## 4. Huecos y riesgos

- **QA:** el escenario de prueba de cliente todavía no es un entregable. Correr el arnés desde la Factory metería credenciales de staging
  y la llave de OpenAI en la sandbox (va contra la regla del 28/11: ninguna llave fuera de la Factory).
- **Política de IA (no existe):** la SF manda código e hilos de issues a Anthropic; si un issue cita la conversación de un paciente, esa
  conversación va a Anthropic y a E2B; el holdout sale de conversaciones reales. Sentry ya resolvió su parte ("sin contenido"); falta la
  misma regla para la Factory.
- **Costo:** un solo workspace `factory` para los dos productos: no se puede atribuir costo por producto. Con una llave por producto la
  atribución sale gratis.
- **Separación CC/Agenttia:** la SF es un solo servidor, una base, una memoria de Mastra y una cuenta de E2B. Confirmar si la memoria
  observacional está aislada por proyecto y a qué repos da acceso el `GH_TOKEN` (pendiente del 22/11).
- **Bus factor 1:** Juan Carlos es dueño de todos los gates.

## 5. Orden de arranque (propuesto el 23/11, ajustado el 28/11)

1. **Llevar la 0.24 a 4 intervenciones:** *Auto-start runs* y la regla `/plan` (en curso desde el 28/11). Anotar la hora de cada etapa
   para tener el costo por etapa. ~~Revisión del plan en un GitHub Action con Opus~~ (descartado el 28/11).
2. **Entrada de la Factory a CC con el carril "fix acotado", después del 29/11.** Antes hay que cerrar: el alcance del `GH_TOKEN`; el
   gate (GitHub Pro en `alephart` o regla humana aceptada); una política de IA mínima (código sí, conversaciones no); la llave de
   Anthropic por producto. La línea base DORA de CC ya existe ([[dora-cc-y-agenttia]]).
3. **Retro con métricas** para decidir entre el segundo carril (conocimiento o código, que espera el modelo de conocimiento) y la subida
   a la 0.29.

## Preguntas abiertas

1. ¿El "express" es el de ≤ 2 puntos? Si es así, ¿salta la revisión del plan o la hace un modelo barato?
2. ¿El carril de conocimiento vive en la SF (diagnóstico y arnés) o en la operación de producto, con Nicole?
3. ¿GitHub Pro en `alephart` antes de meter la Factory en CC, o el merge humano como único gate?
4. ¿Una llave o workspace de Anthropic por producto dentro de la Factory?
5. ¿Dónde está hoy Sentry "en uso"?
6. ¿Qué opción de plugin (A, B o C)?
