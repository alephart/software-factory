---
tags: [modelo, diagramas, factory]
creado: 2026-11-06
actualizado: 2026-11-28
---

# Diagramas de la fábrica

Volver a [[README]] · Plan: [[plan-fabrica-2026-10-24]] · Costo: [[costo-por-item-2026-11-02]] · Estado: [[00-estado-actual]]

> **Versión visual (la que se usa para explicar):** lienzo de Claude Design «Software Factory · diagramas» —
> https://claude.ai/artifact/AwAuCkjgLVqRpcatthcU7j (01 Cómo funciona hoy · 02 Avance del plan · 03 A, B, C y D · 04 Seguridad y equipo rojo ·
> 05–08 aislamiento y costo · 09 Con Auto-start y /plan).
> Esta nota guarda las mismas ideas en Mermaid para leerlas dentro del vault. **Esta nota y el lienzo están al 28/11**
> (lámina 09 nueva: flujo con las automatizaciones). No se sincronizan solos: al cambiar uno, actualizar el otro. Copia versionada del lienzo en [[lienzo/README|lienzo/]].

## 01 · Cómo funciona hoy (al 28/11)

Un issue va de Plane al merge pasando por cinco skills propias. Ninguna etapa avanza sola: cada paso entre etapas lo da una persona,
y el merge también. Desde el 22/11 los agentes trabajan en sandboxes de E2B. **6 intervenciones humanas por ítem** (en naranja).

```mermaid
flowchart TB
  subgraph PLANE["Plane · producto decide el qué y el si"]
    P1["Solicitud en Intake<br/>AG INBOX · CC REQUEST"]:::human
    P2{"Triage de producto<br/>¿va por la Factory?"}:::human
    P1 --> P2
  end
  P2 -- "destino:persona o decision" --> PX["Lo resuelve una persona<br/>fuera de la Factory"]:::neutral
  P2 -- "destino:factory" --> G1

  subgraph GH["GitHub · factory-sandbox, repo de prueba"]
    G1["Issue con origen:plane"]:::artifact
    TR["Solo autores con write, maintain o admin<br/>despiertan a la Factory · las skills ignoran<br/>comentarios de autores no confiables"]:::guard
  end
  TR -.-> G1

  subgraph WORK["Tablero Work · factory.alephart.co en Railway"]
    W1["Tarjeta en Intake"]:::artifact
    H0(["1 · Persona pulsa Investigate"]):::human
    T1["factory-triage<br/>publica el triage · máx. 400 palabras"]:::agent
    H1(["2 · Persona responde las preguntas<br/>en un comentario nuevo"]):::human
    H2(["3 · Persona mueve a Planning<br/>= aprueba el triage"]):::human
    PL["factory-plan<br/>plan vN en el issue y en docs/tasks"]:::agent
    H4(["4 · Persona abre una sesión nueva<br/>con Opus"]):::human
    PR["factory-plan-review<br/>solo lee · máx. 500 palabras"]:::agent
    V{"Veredicto del plan"}:::gate
    H5(["Persona pide el plan vN+1<br/>en la sesión de la tarjeta"]):::human
    H3(["5 · Persona pulsa Build"]):::human
    GATE1{{"Gate del tablero<br/>¿tiene plan:aprobado?"}}:::gate
    REJ["Transición rechazada"]:::neutral
    B["Builder de Mastra<br/>implementa el último plan y abre el PR"]:::agent
  end
  SB["Sandbox E2B · 60 min · 4 GB<br/>sin secretos del servidor · solo GH_TOKEN"]:::guard
  G1 --> W1 --> H0 --> T1 --> H1 --> H2 --> PL --> H4 --> PR --> V
  V -- "AJUSTAR o REPLANTEAR" --> H5 --> PL
  V -- "APROBAR y pone la etiqueta" --> H3 --> GATE1
  GATE1 -- "no" --> REJ
  GATE1 -- "sí" --> B
  B -. "corre en" .- SB

  subgraph REV["Tablero Review · la tarjeta la crea el webhook"]
    H6(["6 · Persona pulsa Review"]):::human
    R1["factory-review<br/>Verdict + Reviewed head"]:::agent
    R2{"¿approve?"}:::gate
    RB["El builder corrige y empuja"]:::agent
    RR["factory-rereview"]:::agent
    FV{{"Check factory-verdict<br/>desde 2 rondas exige además<br/>un Approve humano"}}:::gate
  end
  B --> H6 --> R1 --> R2
  R2 -- "request changes" --> RB --> RR --> R2
  R2 -- "approve" --> FV
  FV --> M(["7 · Merge humano"]):::human --> DN["Done · tarjetas cerradas"]:::done

  classDef human fill:#fdecc8,stroke:#b7791f,color:#3b2a06
  classDef agent fill:#dbeafe,stroke:#2563eb,color:#0b2447
  classDef gate fill:#fde2e1,stroke:#c0392b,color:#4a1410,stroke-width:2px
  classDef artifact fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef guard fill:#dcf5e7,stroke:#1f8a52,color:#0c3a22
  classDef neutral fill:#f5f6f8,stroke:#a0a9b4,color:#3e4c59
  classDef done fill:#c9efd9,stroke:#1f8a52,color:#0c3a22,stroke-width:2px
```

*Flujo actual en factory-sandbox. El 2 (responder) y el 3 (mover) son dos pasos; el 4 es manual porque la 0.24 no deja elegir modelo por etapa.*

## 01b · Cómo va a funcionar con las automatizaciones de la 0.24 (en construcción, 28/11)

Dos ramas de `factory-server`, una a la vez: *Auto-start runs* con una regla de comentarios propia, y la regla `/plan`. La revisión
del plan sigue manual con Opus (ninguna llave sale de la Factory). **De 6 a 4 intervenciones.** En verde, lo que pasa solo.

```mermaid
flowchart TB
  W1["Issue nuevo de un autor con escritura<br/>→ tarjeta en Intake"]:::artifact
  T1["factory-triage arranca solo<br/>Auto-start runs · rama 1"]:::auto
  H1(["1 · Persona responde el triage<br/>con /plan en el comentario"]):::human
  RULE{{"Regla propia de comentarios · rama 2<br/>¿/plan o /triage, autor con escritura y tarjeta en Triage?"}}:::gate
  NADA["No pasa nada<br/>sin re-triage ni cambio de etapa<br/>editar o borrar tampoco hace nada"]:::neutral
  RT["/triage rehace el triage<br/>con el texto actual · rama 2"]:::auto
  PL["Pasa a Planning solo<br/>factory-plan publica el plan vN"]:::auto
  H2(["2 · Persona abre una sesión nueva con Opus<br/>factory-plan-review"]):::human
  V{"Veredicto del plan"}:::gate
  H5(["Persona pide el plan vN+1"]):::human
  H3(["3 · Persona pulsa Build"]):::human
  GATE1{{"Gate · ¿plan:aprobado?"}}:::gate
  B["Builder en E2B · abre el PR"]:::agent
  R1["factory-review arranca sola<br/>Auto-start runs · rama 1"]:::auto
  R2{"¿approve?"}:::gate
  RB["Builder corrige · factory-rereview"]:::agent
  FV{{"factory-verdict"}}:::gate
  M(["4 · Merge humano"]):::human
  W1 --> T1 --> H1 --> RULE
  RULE -- "no" --> NADA
  RULE -- "/triage" --> RT --> H1
  RULE -- "sí" --> PL --> H2 --> V
  V -- "AJUSTAR o REPLANTEAR" --> H5 --> PL
  V -- "APROBAR" --> H3 --> GATE1 -- "sí" --> B --> R1 --> R2
  R2 -- "request changes" --> RB --> R2
  R2 -- "approve" --> FV --> M

  NOTE["Cuidados<br/>· un issue de autor sin permiso sigue pidiendo aprobación<br/>· Auto-start solo en el proyecto de factory-sandbox<br/>· comentar en Planning ya no dispara un re-triage"]:::guard
  NOTE -.- RULE

  classDef human fill:#fdecc8,stroke:#b7791f,color:#3b2a06
  classDef agent fill:#dbeafe,stroke:#2563eb,color:#0b2447
  classDef auto fill:#c9efd9,stroke:#1f8a52,color:#0c3a22,stroke-width:2px
  classDef gate fill:#fde2e1,stroke:#c0392b,color:#4a1410,stroke-width:2px
  classDef artifact fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef guard fill:#dcf5e7,stroke:#1f8a52,color:#0c3a22
  classDef neutral fill:#f5f6f8,stroke:#a0a9b4,color:#3e4c59
```

*Lo que se construye ahora. Cada rama se prueba con un issue nuevo de factory-sandbox y se mide contra el #27 (~USD 4,4; ~20 min de trabajo real).*

## 02 · Avance del plan hasta la meta

Desde el 16/11 **CC es el primer producto** de la Factory y Agenttia está en pausa. La fase 4 tiene E2B y respaldo hechos (22/11);
ahora se bajan las intervenciones en la 0.24 y después se sube Mastra a la 0.29.

> Estado revisado el 28/11 en el vault, el código de `factory-server` y la entrada del 22/11.

```mermaid
flowchart TB
  subgraph FAB["Fábrica · FACTORY-11"]
    B0["Bloque 0 · Higiene<br/>límites de interacción ✓ · regla de confianza ✓<br/>falta: proyecto SANDBOX, labels destino, invitar a Nicole"]:::partial
    B1["Bloque 1 · Servidor en Railway ✓<br/>29/10 · issue 19 → PR 20 → Done"]:::done
    B2["Bloque 2 · Gate completo ✓<br/>02/11 · request changes en vivo<br/>y tope de rondas con persona"]:::done
    B0 --> B1 --> B2
  end

  subgraph F4["Fase 4 · aislamiento, respaldo y menos intervenciones"]
    E2B["4.1 · E2B ✓ 22/11<br/>#27 → PR #28 · sin secretos del servidor"]:::done
    BK["4.1b · Respaldo diario a R2 ✓ 22/11<br/>restauración probada"]:::done
    INT["Bajar intervenciones en la 0.24<br/>de 6 a 4 · Auto-start y /plan · 28/11"]:::active
    UPG["Subir Mastra 0.24 → 0.29<br/>ítem propio · rehace tablero y gate"]:::todo
    CLN["Limpieza de sandboxes pausadas<br/>y medir el monorepo"]:::todo
    E2B --> INT --> UPG
    BK --> UPG
    E2B --> CLN
  end
  B2 --> E2B
  B2 --> BK

  subgraph COST["FACTORY-12 · costo por ítem"]
    F1["1A · Reviews propias y cortas ✓<br/>issue 24 · USD 4,86 · −29%"]:::done
    F1c["En E2B ✓ · #27 · ~USD 4,4<br/>revisión del plan con Sonnet: no comparable"]:::done
    F2["2 · Modelo por etapa<br/>ni la 0.29 lo trae"]:::todo
    F3["3 · Carril express = A"]:::todo
    F4n["4 · Memoria observacional"]:::todo
    F1 --> F1c --> F2 --> F3 --> F4n
  end
  B2 --> F1

  subgraph CC["CC · primer producto desde el 16/11"]
    C1["3.1 · staging y producción ✓ 07/11<br/>Wait for CI"]:::done
    DORA["Línea base DORA ✓ 28/11<br/>medición mensual · falta recuperación"]:::partial
    SEP["3 · Separar CC y Agenttia ✓<br/>ADR 040 aceptado 16/11 · falta su commit"]:::partial
    CZ["Congelado 23–28/11 · EMA<br/>autodeploy vuelve el 29/11"]:::hard
    GHT["Antes de la App en CC:<br/>alcance del GH_TOKEN"]:::todo
    TM["Protección de ramas<br/>GitHub Pro en alephart o CI + Wait for CI"]:::todo
    APP["App de la Factory en CC"]:::todo
    C2["3.2 · Sentry · sin fecha"]:::todo
    E1N["E1 · escáneres de seguridad en CI"]:::todo
    C1 --> SEP --> GHT --> APP
    C1 --> DORA
    DORA -. "compara" .-> APP
    C1 --> CZ
    TM --> APP
    C1 --> C2
  end
  E2B --> GHT
  UPG -. "orden por decidir" .-> APP

  AG["Agenttia en pausa desde el 16/11<br/>staging deja de desplegar el 1/12<br/>riesgo aceptado · plan B de ~10 min"]:::later

  GOAL(["META · un ítem de CC recorre<br/>Plane → Factory → merge con factory-verdict<br/>y aislamiento real"]):::goal
  APP --> GOAL
  GOAL -. "después" .-> E1N
  GOAL -.-> AG

  classDef done fill:#c9efd9,stroke:#1f8a52,color:#0c3a22,stroke-width:2px
  classDef partial fill:#e6f4d7,stroke:#5f8a1f,color:#24360a,stroke-dasharray:5 3
  classDef active fill:#fdecc8,stroke:#b7791f,color:#3b2a06,stroke-width:2px
  classDef todo fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef hard fill:#fde2e1,stroke:#c0392b,color:#4a1410,stroke-width:2px
  classDef goal fill:#d6f0f0,stroke:#0f6e6e,color:#06302f,stroke-width:3px
  classDef later fill:#f5f6f8,stroke:#a0a9b4,color:#3e4c59,stroke-dasharray:3 3
```

*Bloques con su estado y dependencias, hasta la meta en CC. El orden entre la subida a la 0.29 y la entrada a CC no está decidido.*

```mermaid
gantt
  title Calendario del plan, fechas del vault
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section Fábrica
    Bloque 1 · servidor en Railway       :done, b1, 2026-10-26, 2026-10-29
    Bloque 2 · gate completo             :done, b2, 2026-10-29, 2026-11-02
    FACTORY-12 1A fusionado              :done, f12, 2026-11-02, 1d
    4.1 E2B y 4.1b respaldo              :done, f4, 2026-11-16, 2026-11-22
    Bajar intervenciones en la 0.24 arranca :milestone, int, 2026-11-28, 0d
  section CC
    3.1 Railway en staging               :done, c1s, 2026-10-26, 2026-11-07
    3.1 Railway en producción            :done, c1p, 2026-11-07, 1d
    Separar CC y Agenttia · ADR 040      :done, sep, 2026-11-08, 2026-11-16
    Autodeploy de producción apagado     :crit, off, 2026-11-22, 2026-11-29
    Congelado por el congreso de EMA     :crit, frz, 2026-11-23, 2026-11-28
  section Agenttia
    En pausa desde el 16/11              :ag, 2026-11-16, 2026-12-01
    Staging deja de desplegar · REQUEST-9 :milestone, crit, r9, 2026-12-01, 0d
```

*Solo las fechas que están escritas en el vault. La subida a la 0.29 y la entrada a CC no tienen fecha.*

## 03 · Qué se logra con A, B, C y D

Las cuatro piezas que se toman de ECC se enchufan en etapas que ya existen; ninguna crea un pipeline paralelo. Cada una trae su logro y su prioridad en el orden acordado.

```mermaid
flowchart TB
  TRI["factory-triage"]:::agent --> PLN["factory-plan"]:::agent --> PRV["factory-plan-review"]:::agent --> BLD["Build"]:::agent --> REV["factory-review<br/>y factory-rereview"]:::agent --> MRG(["Merge humano"]):::human

  A["A · prioridad 2<br/>Clasificar el tamaño en el triage<br/>puntos · contrato o dependencia nueva · ambigüedad"]:::proposal
  AL["Logro A · menos costo y tiempo<br/>en los ítems pequeños"]:::outcome
  A -.-> TRI
  A --- AL
  PLN -- "carril express · ≤ 2 puntos" --> HX(["Persona pone plan:aprobado<br/>sin revisión del plan"]):::human --> BLD

  B["B · prioridad 5<br/>Disciplina en el build: un bug se reproduce<br/>con una prueba que falla y se verifica antes del PR<br/>skill propia si Mastra lo permite, si no vía AGENTS.md"]:::proposal
  BL["Logro B · menos rondas<br/>de request changes"]:::outcome
  B -.-> BLD
  B --- BL

  C["C · prioridad 4<br/>Listas por stack en references/<br/>Supabase y RLS · RAG · React Native · Cloudflare<br/>se cargan solo si el diff toca el área"]:::proposal
  CL["Logro C · más hallazgos de dominio<br/>sin inflar cada review"]:::outcome
  C -.-> REV
  C --- CL

  REV -- "hallazgos" --> D["D · prioridad 7, necesita historial<br/>Registro de hallazgos: el que se repite<br/>se vuelve regla o chequeo"]:::proposal
  D -. "regla nueva" .-> BLD
  D -. "chequeo nuevo" .-> REV
  DL["Logro D · errores repetidos se vuelven<br/>chequeos automáticos · nivel 3 de madurez"]:::outcome
  D --- DL

  classDef agent fill:#dbeafe,stroke:#2563eb,color:#0b2447
  classDef human fill:#fdecc8,stroke:#b7791f,color:#3b2a06
  classDef proposal fill:#ffffff,stroke:#0f6e6e,color:#06302f,stroke-width:2px,stroke-dasharray:6 3
  classDef outcome fill:#d6f0f0,stroke:#0f6e6e,color:#06302f
```

*Dónde entra cada pieza en el flujo y qué logra. B depende de si Mastra deja reemplazar el builder.*

## 04 · Seguridad: lo que hay, lo que falta y la propuesta

Las defensas actuales son pasivas. La propuesta E agrega un equipo rojo en tres capas, de la más barata a la más cara. Sus reportes entran por el Intake privado y cada falla encontrada se queda como prueba de regresión.

```mermaid
flowchart LR
  subgraph HOY["Defensas que ya existen"]
    direction TB
    S1["Solo autores de confianza activan la Factory<br/>y cuentan como respuesta humana"]:::guard
    S2["La review bloquea inyecciones en el PR<br/>y no corre pruebas que salen a la red<br/>o leen credenciales"]:::guard
    S3["Cero credenciales de producción<br/>solo repos de prueba"]:::guard
    S4["Merge humano + factory-verdict"]:::guard
    S5["Review de tenancy y RLS<br/>RLS probada con otro tenant"]:::guard
    S6["Sandboxes E2B sin secretos del servidor<br/>las llaves de modelo quedan en la Factory"]:::guard
  end

  subgraph GAP["Huecos"]
    direction TB
    H1["El GH_TOKEN de la sandbox cubre toda la instalación<br/>de la App · aislamiento real con E2B desde el 22/11<br/>del 27/10 al 02/11 corrió como root"]:::risk
    H2["CI sin escaneos<br/>solo typecheck, lint y pruebas"]:::risk
    H3["Agentes conversacionales<br/>sin pruebas de ataque"]:::risk
    H4["Nadie ataca la fábrica"]:::risk
  end

  X1["Acotar el token antes de la App en CC<br/>4.1 · E2B ✓ 22/11"]:::todo
  X2["E1 · escáneres"]:::proposal
  X3["E2 · escenarios de ataque"]:::proposal
  X4["E3 · agente atacante"]:::proposal
  H1 -- "lo cubre" --> X1
  H2 -- "lo cubre" --> X2
  H3 -- "lo cubre" --> X3
  H4 -- "lo cubre" --> X4
  HOY ~~~ GAP

  classDef guard fill:#dcf5e7,stroke:#1f8a52,color:#0c3a22
  classDef risk fill:#fff1f0,stroke:#c0392b,color:#4a1410,stroke-dasharray:5 3
  classDef proposal fill:#ffffff,stroke:#0f6e6e,color:#06302f,stroke-width:2px,stroke-dasharray:6 3
  classDef todo fill:#eef1f4,stroke:#7b8794,color:#1f2933
```

*Lo que ya protege a la fábrica y a los productos, y qué cubre cada hueco.*

```mermaid
flowchart TB
  E2B["4.1 · E2B · aislamiento real ✓ 22/11"]:::todo
  subgraph PROP["Propuesta E · equipo rojo en tres capas"]
    E1["E1 · Escáneres en CI · prioridad 1<br/>Gitleaks · pnpm audit u osv-scanner · Dependabot<br/>Semgrep · advisors de Supabase"]:::proposal
    E2["E2 · Escenarios de ataque · prioridad 3<br/>sobre kit/harness, solo contra staging<br/>inyección · cruce de clínicas<br/>fuga de prompt o datos · abuso de tools"]:::proposal
    E3["E3 · Agente atacante factory-redteam · prioridad 6<br/>alcance escrito · solo staging<br/>credenciales de solo lectura"]:::proposal
  end
  E2B -- "habilita" --> E3

  FAB["La fábrica<br/>factory-server · sandbox · GitHub App"]:::target
  PRD["Los productos en staging · CC y Agenttia<br/>por su endpoint, nunca por la API de WhatsApp"]:::target
  E1 -- "escanea repos" --> FAB
  E1 -- "escanea repos" --> PRD
  E2 -- "ataca agentes" --> PRD
  E3 -- "ataca" --> FAB
  E3 -- "ataca" --> PRD

  RPT["Reporte privado<br/>repo privado o security advisory<br/>nunca un issue público"]:::artifact
  FAB -- "hallazgos" --> RPT
  PRD -- "hallazgos" --> RPT
  RPT --> INT["Intake → triage → corrección<br/>por el flujo normal de la Factory"]:::agent
  INT --> REG["Cada falla queda como<br/>escenario o regla de regresión"]:::outcome
  REG -. "alimenta" .-> E2

  classDef proposal fill:#ffffff,stroke:#0f6e6e,color:#06302f,stroke-width:2px,stroke-dasharray:6 3
  classDef todo fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef target fill:#e8e4f8,stroke:#5b4bb7,color:#1e1650
  classDef artifact fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef agent fill:#dbeafe,stroke:#2563eb,color:#0b2447
  classDef outcome fill:#d6f0f0,stroke:#0f6e6e,color:#06302f
```

*Las tres capas, qué atacan y cómo vuelve cada hallazgo al flujo. E3 solo arranca después de E2B.*

## 05 · Orden acordado

Orden de las piezas de ECC y del equipo rojo entre sí. En el orden general del 07/11, E1 va sexto: después de separar CC y Agenttia, montar Agenttia y E2B. En la fábrica, A llega después del modelo por etapa (las pruebas de 1A ya están). E2, B y E3 tienen requisitos que hay que cumplir antes.

```mermaid
flowchart TB
  subgraph CCF["Por el flujo de CC"]
    O1["1 · E1<br/>escáneres en CI"]:::p1
  end
  subgraph FACT["Por la fábrica"]
    PRE["FACTORY-12<br/>pruebas de 1A ✓ → modelo por etapa"]:::todo
    O2["2 · A<br/>carril express"]:::p2
    O3["3 · E2<br/>escenarios de ataque"]:::p2
    O4["4 · C<br/>listas por stack"]:::p3
    O5["5 · B<br/>disciplina en el build"]:::p3
    O6["6 · E3<br/>agente atacante"]:::p3
    O7["7 · D<br/>ciclo de aprendizaje"]:::p3
    PRE --> O2 --> O3 --> O4 --> O5 --> O6 --> O7
  end
  E2B["4.1 · E2B ✓ 22/11"]:::hard
  E2B -- "requisito" --> O6
  HAR["kit/harness instalado<br/>primera instalación: Agenttia"]:::hard
  HAR -- "requisito" --> O3
  MQ["Leer el código de Mastra:<br/>¿se puede reemplazar el builder?"]:::hard
  MQ -- "requisito" --> O5
  O1 -. "en paralelo" .-> O2

  classDef p1 fill:#0f6e6e,stroke:#0f6e6e,color:#ffffff,stroke-width:2px
  classDef p2 fill:#d6f0f0,stroke:#0f6e6e,color:#06302f,stroke-width:2px
  classDef p3 fill:#ffffff,stroke:#0f6e6e,color:#06302f
  classDef todo fill:#eef1f4,stroke:#7b8794,color:#1f2933
  classDef hard fill:#fde2e1,stroke:#c0392b,color:#4a1410
```

*Los siete ítems en orden, con los requisitos que bloquean a E2, B y E3.*
