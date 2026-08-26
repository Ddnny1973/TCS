# Libreto Maestro: Presentación "Despertemos que nos dejó el bus"
> **Documento Permanente** para consolidación de contexto, benchmarks, nivel de adopción y preguntas de encuesta.  
> Actualizado: 2026-08-05 | Compilado de: Claude, ChatGPT, Gemini, Copilot 365, GitHub Copilot + web research  
> **Propósito:** Fuente única de verdad para todas las conversaciones futuras con distintos agentes de IA

---

## 📋 TABLA DE CONTENIDOS
1. [Contexto profesional](#1-contexto-profesional)
2. [Stack de herramientas IA](#2-stack-de-herramientas-ia)
3. [Casos de uso reales por categoría](#3-casos-de-uso-reales-por-categoría)
4. [Análisis de productividad y benchmarks globales](#4-análisis-de-productividad-y-benchmarks-globales)
5. [Tu posición en la escala global](#5-tu-posición-en-la-escala-global)
6. [Encuesta inicial para participantes](#6-encuesta-inicial-para-participantes)
7. [Temas por desarrollar para la charla](#7-temas-por-desarrollar-para-la-charla)
8. [Segunda parte (guión): casos de uso y demostraciones](#11-segunda-parte-guión-casos-de-uso-y-demostraciones-30-min)

---

## 1. CONTEXTO PROFESIONAL

**Rol:**
- Cloud/data engineer y arquitecto en Bancolombia, Centro de Excelencia (CdeE) de Arquitectura TI
- Freelancer / gestorconsultoria.com.co (pymes, firmas de abogados, condominio management)
- Stack: Windows/PowerShell, VSCode, Python, SQL, AWS (Glue, Athena, Lake Formation, Lambda, CloudFormation)

**Enfoque en IA:**
- **No** reemplaza el criterio técnico
- **Sí** amplifica productividad, acelera debugging, reduce noise, mejora documentación
- Multi-modelo: elige la herramienta según la tarea, no se queda con una sola opinión

---

## 2. STACK DE HERRAMIENTAS IA

| Herramienta | Frecuencia | Caso de Uso Principal | Fortaleza Clave |
|---|---|---|---|
| **Claude** | 3-4x/día | Análisis profundo, arquitectura, debugging, documentación técnica | Contexto largo (100K tokens), reasoning complejo |
| **GitHub Copilot (VSC)** | 15-20x/día | Autocompletado, boilerplate, funciones repetitivas, pruebas | Velocidad inline, integrado en IDE, Haiku eficiente |
| **ChatGPT** | 2-3x/día | Validación rápida, explicaciones conceptuales, lluvia de ideas | Conversación estructurada, segunda opinión |
| **Gemini** | 1-2x/día | Extracción documental (PDFs legales), búsquedas rápidas | Análisis de imágenes/docs, contexto extendido |
| **Copilot 365** | 5-6x/día | Chat empresarial, procesos TCS, resúmenes, documentación corporativa | Integración Microsoft, acceso a docs internos |

**Patrón de uso real (día típico):**
- 09:00 → Jira issue → Copilot-365 (buscar precedentes)
- 09:15 → GitHub Copilot (generar boilerplate logging)
- 09:30 → AWS CLI + Claude (paste logs, identificar raíz)
- 10:00 → Copilot (refactorización)
- 10:30 → ChatGPT (validar decisión arquitectura)
- 10:45 → Deploy (hecho, documentado)

---

## 3. CASOS DE USO REALES POR CATEGORÍA

### 3.1 Arquitectura y Desarrollo Cloud (Bancolombia/CdeE)

**CloudCenter (data lake AWS):**
- Debugging de Lambda orquestación Glue crawler (EntityNotFoundException no manejada)
- Tareas Athena/Lake Formation: DDL, partition management, LF-Tag permissions
- Métrica de impacto: MTTR 2-3h → 15 min con IA (paste logs en Claude)

**NubEco (agente conversacional CloudCenter sobre Bedrock):**
- Arquitectura MCP Lambda routing a herramientas especializadas (calculateCO2, queryAgent, searchApplicationCode)
- Pipelines CloudFormation IaC, versionamiento/alias Bedrock Agent
- Validación multi-modelo de decisiones arquitectura (Claude → ChatGPT → Copilot)

**ArcKit (pipeline adherencia arquitectónica):**
- Evaluación de ~49 model IDs de AWS Bedrock
- Comparativa Haiku 4.5 vs Sonnet 4.5 (costo, latencia, accuracy)
- Decisión final basada en análisis con IA + criterio humano

**Copilot Studio:**
- Agente para base de conocimiento gobierno de IA / UDZ de Bancolombia
- Generación de documentación corporativa sobre políticas de IA

---

### 3.2 Desarrollo y Debugging Glue/Spark SQL

**Caso: Job en producción a las 2 AM, error confuso**
```
Workflow típico:
1. CloudWatch logs (300 líneas) → paste en Claude
2. Claude identifica: "línea 289, Missing partition, Glue Catalog tiene phantom partitions"
3. GitHub Copilot genera fix pattern (try/except con logging)
4. ChatGPT valida si es Spark nativo o custom
5. Deploy a dev → test local con Haiku/Copilot sugiriendo el fix
Tiempo total: 30 min vs 2-3h antes
```

**Refactorización SQL con CTEs:**
- Query 200 líneas → IA genera estructura de CTEs propuesta
- Copilot valida sintaxis en VSCode (si autocompleta igual → estamos bien)
- Run en Athena → COUNT debe coincidir con original (no cambió lógica ✓)
- Resultado: maintainability ↑ 60%, debugging futuro más fácil

**Optimización de rendimiento Glue:**
- Job 45 min → debería ser 8 min
- Claude: análisis de 3 hipótesis (cache eviction, UDF Python, particiones S3)
- Copilot: reemplazar UDF con SQL nativa transform_keys() → -30% tiempo
- Resultado final: 45 min → 9 min (5x improvement)

---

### 3.3 Automatización (n8n) — Profesional y Consultoría

**Agenda Manuela (self-hosted):**
- Stack: WhatsApp/Telegram + Google Calendar + Agente IA + Postgres chat memory
- Instancia n8n en AlmaLinux en n8n.gestorconsultoria.com.co

**Clientes de consultoría:**
- **Naranja Jurídica (law firm):** workflow n8n conciliación bancaria + detección duplicados Levenshtein + Google Apps Script macro
- **Mesa Barreneche y Cía:** procesamiento pólizas seguros en PDF vía n8n
- **Grupo Contable (accounting):** migración 2x EC2 Windows Server, CloudWatch setup, OS migration planning

**Troubleshooting complejo:**
- Migración Google Drive (6.000 subcarpetas) fallida → 4.000 huérfanas
- Uso: Google Drive API v3 vía n8n + IA para diagnóstico
- IA ayudó: generar queries optimizadas, auditoría local con Python, template para Google Support
- Resultado: plan de recuperación de 3 fases documentado

---

### 3.4 Gestión de Conocimiento Personal

**"Cerebro Digital" (en construcción):**
- Base de conocimiento personal estilo Obsidian, Markdown en repos locales
- Hoy: **GitHub Copilot en VSCode** la actualiza (le pides constantemente que mantenga)
- Futuro: **Servidor MCP local** (stdio) para que **Claude también lea** → compartir contexto entre Copilot y Claude sin duplicar mantenimiento
- **Esto es RAG casero/contextual** — conexión directa con charla 3 (RAG)
- Ruta: `C:\Users\EQUIPO\Mi unidad\Repos\CLD0014001_CloudCenter_GluJobs_gjob\docs\brain`
- MCP repo: `C:\Users\EQUIPO\Mi unidad\ReposPersonal\mcp-cerebro-digital\server.py`

**Infraestructura self-hosted:**
- n8n, Metabase, Odoo en Hetzner + AWS
- Metabase como BI-as-a-service para clientes de condominio management
- Odoo 18 Docker multi-tenant

---

## 4. ANÁLISIS DE PRODUCTIVIDAD Y BENCHMARKS GLOBALES

### 4.1 ¿Son 11 horas semanales mucho o poco?

**Dato global (2026):**
<cite index="8-1">Promedio de desarrolladores: 3.6 horas/semana ahorradas (DX, 135k developers)</cite>

<cite index="8-1">Daily AI users: 4.1 horas/semana; Staff+ engineers usando IA diario: 4.4 horas/semana</cite>

<cite index="12-1">JetBrains (24.534 developers): 89% ahorran al menos 1 hora/semana, 20% ahorra 8+ horas (1 día completo/semana)</cite>

<cite index="11-1">33.5% de daily AI users ahorran 4+ horas semanales; solo 11.5% de weekly users alcanzan eso</cite>

**Tu situación: 11h/semana**
- **Percentil:** 75-80 (top 20-25%)
- **Categoría:** Advanced daily user (no experto senior, pero bien arriba del promedio)
- **Interpretación:** No es outlier irreal, pero sí está 2.5-3x arriba del promedio
- **Por qué:** Usas 5 herramientas, multi-modelo validation, entiendes cuándo y cómo preguntar

**Desglose estimado de esas 11h:**
- Copilot (15-20 usos/día) → ~5h/semana (autocompletado, menos typing)
- Claude (3-4 usos/día) → ~3.5h/semana (debugging, análisis profundo, documentación)
- ChatGPT (2-3 usos/día) → ~1.5h/semana (validación rápida, segunda opinión)
- Copilot-365 + Gemini → ~1h/semana (búsquedas, síntesis, procesos corporativos)

---

### 4.2 Contexto de Datos Engineers / Cloud Architects (2026)

<cite index="7-1">70% de data practitioners usan IA para desarrollo de código, 50% para documentación. Ahorro típico: 3-4 horas/semana reportado por ingenieros reales</cite>

<cite index="10-1">Over 50% of code is now generated by AI (Q2 2026). Top-quartile teams: 40-60% AI code share. Industry average: 15-25% AI code share</cite>

**Tu posición comparada:**
- Uso de IA: Daily, multi-herramienta → Arriba del promedio de data engineers
- Productividad: 11h/semana → Percentil 75-80, comparable a "Staff+ engineers using AI daily"
- Adopción: 5 herramientas, validación multi-modelo → Avanzado, no casual

---

## 5. TU POSICIÓN EN LA ESCALA GLOBAL

### Niveles de Adopción (2026)

| Nivel | Descripción | Tiempo Ahorrado | Frecuencia | Tu Estatus |
|---|---|---|---|---|
| **0 - No User** | "IA no es para mí" | 0h/semana | Never | ❌ |
| **1 - Experimental** | Pruebo ocasionalmente, no sé si funciona | 0-1h/semana | 1-2x/semana | ❌ |
| **2 - Casual** | Uso para tareas puntuales, sin plan | 1-2h/semana | 2-3x/semana | ❌ |
| **3 - Regular** | Integrada en flujo diario, 1-2 herramientas | 2-4h/semana | Daily, simple | ❌ |
| **4 - Advanced** | Multi-modelo, validación cruzada, estrategia clara | 4-7h/semana | Daily, intenso | ✅ **TÚ ESTÁS AQUÍ** |
| **5 - Expert** | Enseña a otros, optimiza prompts, RAG/agents propios | 7-12h+/semana | Hyper-intenso | ⚠️ Cercano |
| **6 - Research/ML** | Fine-tuning, custom models, LLMOps | Variable | Especializado | ❌ (otro perfil) |

**Análisis tu posición (Nivel 4 → Nivel 5):**
- ✅ Multi-modelo (Claude, ChatGPT, Gemini, Copilot, Copilot-365)
- ✅ Validación cruzada ("second opinion" sistemática)
- ✅ Estrategia clara por tarea (coding → Copilot/Haiku, arquitectura → Claude, validación → ChatGPT)
- ✅ Casos de uso críticos resueltos (debugging producción, refactorización, optimización)
- ✅ Documentación de patrones (esto que estamos haciendo)
- ⚠️ No (aún) enseñando a otros de forma sistemática
- ⚠️ No (aún) armado propio RAG con MCP local (en construcción)
- ⚠️ No fine-tuning ni custom models

**Conclusión:** Eres **Advanced daily user** (Nivel 4-4.5), con camino claro hacia Expert (Nivel 5) cuando consolides el MCP local + comiences a documentar/enseñar patrones a otros.

---

## 6. ENCUESTA INICIAL PARA PARTICIPANTES

### Objetivo
Entender el punto de partida de la audiencia antes de la charla, **no para juzgar**, sino para:
- Adaptar ejemplos a su nivel
- Saber cuándo profundizar vs. generalizar
- Identificar pain points específicos

### Encuesta (5 preguntas clave)

**Pregunta 1: ¿Cuánto usas IA en tu trabajo diario?**
- [ ] **Nada** — No uso herramientas de IA (ChatGPT, Claude, Copilot, etc.)
- [ ] **Muy poco** — Menos de 1 hora/semana (pruebas ocasionales)
- [ ] **Poco** — 1-3 horas/semana (uso puntual, sin plan)
- [ ] **Regular** — 3-6 horas/semana (integrada en flujo diario)
- [ ] **Mucho** — 6+ horas/semana (multi-herramienta, validación cruzada)

---

**Pregunta 2: ¿Para qué usas IA principalmente?** *(marca todas las que apliquen)*
- [ ] Generación de código / scripts
- [ ] Debugging / análisis de errores
- [ ] Refactorización o mejora de código existente
- [ ] Documentación / comentarios
- [ ] Explicaciones conceptuales / aprendizaje
- [ ] Optimización de performance
- [ ] Automatización (workflows, n8n, etc.)
- [ ] Análisis de datos / SQL
- [ ] Escritura de documentos / reportes
- [ ] Otra (especifica): _______________

---

**Pregunta 3: ¿Cuál es tu herramienta principal?**
- [ ] GitHub Copilot (en VSCode / IDE)
- [ ] ChatGPT (web)
- [ ] Claude (web)
- [ ] Microsoft Copilot / Copilot 365
- [ ] Gemini / Google AI
- [ ] Cursor (IDE con IA)
- [ ] No tengo una principal, uso varias
- [ ] Otra: _______________

---

**Pregunta 4: ¿Cuál es tu mayor limitación o barrera para usar IA más?**
- [ ] No sé cómo empezar / no sé qué preguntar
- [ ] No confío en la precisión del output
- [ ] Restricciones de permisos en equipos TCS (no puedo instalar/acceder)
- [ ] No tengo acceso a las herramientas que quiero
- [ ] Costo (planes pagos)
- [ ] Falta de formación o documentación clara
- [ ] Privacidad / seguridad de datos (miedo a compartir código)
- [ ] No veo el valor concreto aún
- [ ] Otra: _______________

---

**Pregunta 5: ¿Qué esperas aprender de esta charla?**
- [ ] Cómo elegir qué herramienta usar para cada tarea
- [ ] Cómo mejorar mi productividad (ahorro de tiempo)
- [ ] Cómo validar si la IA me está dando respuestas correctas
- [ ] Cómo superar las limitaciones de seguridad/permisos en TCS
- [ ] Ejemplos prácticos de tu día a día (debugging, refactorización)
- [ ] Cómo estructurar un "cerebro digital" o base de conocimiento personal
- [ ] Impacto en empleabilidad / certificaciones IA
- [ ] Cómo enseñar a otros a usar IA
- [ ] Otra: _______________

---

## 7. TEMAS POR DESARROLLAR PARA LA CHARLA

### 7.1 Apertura (5-7 min)

**Pregunta 1: "¿La IA te quitará el trabajo?"**
- Respuesta corta: **Sí**
- Respuesta larga: **Más temprano que tarde**

→ Esto genera incomodidad (INTENCIONAL, es "despertemos")

**Preguntas de discusión para la audiencia:**
- "¿Quién piensa que NO? ¿Por qué?"
- "¿Quién cree que SÍ, pero en 5-10 años?"
- "¿Alguien cree que ya está pasando?"

**Transición a la lógica:**
Dos mecanismos secuenciales de "pérdida de trabajo":

**Mecanismo 1: Selección Natural por Productividad**
- Competidor usa IA → mejora 3-4h/semana de productividad
- Tú no usas IA → tu productividad es lineal
- Resultado: él hace más y mejor en mismo tiempo
- Empresa elige al más productivo (obvio)
- Tú no pierdes el trabajo hoy, pero mañana "hay un proyecto mejor para alguien que..."

**Mecanismo 2: El Filtro del Excel**
- Cuando toca recorte: planilla de empleados, columnas (antigüedad, desempeño, **certificaciones IA**, etc.)
- Filtras por "tiene certificación IA?" 
- Los que tengan → parte superior de la matriz
- Los que no → parte inferior
- Cuando toca elegir a quién soltar... ya sabes

→ Eso es el gancho motivador para la charla.

---

### 7.2 Mi Caso: Evidencia que Funciona (15-20 min)

**Subsección A: ¿Cuántas herramientas uso? ¿Cuál para qué?**
- Tabla de stack (Claude, ChatGPT, Gemini, Copilot, Copilot-365)
- **Patrón:** No es una sola IA, es un ecosistema
- Cada herramienta tiene su fortaleza
- El que sabe qué preguntar a QUIÉN gana

**Subsección B: Caso real #1 — Debugging Glue Job (DEMO)**
- Logs de error reales (o anónimizados)
- Claude: "esto parece X, verifica Y"
- Resultado: identificado en 2 min vs 2h manual
- **Mensaje:** La IA no escribe la solución, te dice dónde mirar

**Subsección C: Caso real #2 — Refactorización SQL (DEMO)**
- Query antes/después
- Copilot + validación con test
- Mantenibilidad mejorada, sin cambiar lógica
- **Mensaje:** IA para pensar mejor, no solo para teclear menos

**Subsección D: Caso real #3 — Migración Google Drive (DEMO)**
- Problema complejo: 6.000 carpetas, 4.000 huérfanas
- Cómo IA ayudó en diagnosis + plan de recuperación (no solución mágica)
- **Mensaje:** IA como consultor, tú como decision maker

---

### 7.3 Limitaciones de TCS & Cómo las Supero (5-7 min)

**Barrera 1: No puedo instalar extensiones libremente**
- Workaround: Copilot ya está oficial en TCS
- Segunda pantalla: Claude/ChatGPT en navegador

**Barrera 2: Restricciones de API / acceso a internet**
- Separación de contexto: datos sensibles → Copilot-365 (intranet), tech questions → Claude/ChatGPT (web)

**Barrera 3: Versiones limitadas (ChatGPT free, no Plus)**
- Claude + Gemini cubren casos donde necesito contexto largo
- No es "la mejor", es "suficiente + validación cruzada"

**Barrera 4: Falta de confianza en IA**
- Multi-modelo validation: si 3 herramientas dicen lo mismo → confianza sube
- Test local obligatorio: IA genera, yo verifico

**Mensaje clave:** "Restricciones no te bloquean si eres creativo con lo que tienes"

---

### 7.4 Impacto Medible (3-5 min)

**Antes (hipotético, sin IA):**
- Bug en producción → 2-3h debugging
- Refactorización SQL → 4-5h
- Optimización perf → prueba-error (8-10h)
- Documentación → manual (1h por cambio)
- **Total/semana:** ~15h en tareas "auxiliares"

**Con IA (ahora):**
- Bug en producción → 15-20 min
- Refactorización SQL → 30 min (genero + valido)
- Optimización perf → estrategia clara (1.5h vs 10h)
- Documentación → Claude genera, yo ajusto (15 min vs 1h)
- **Total/semana:** ~4h en tareas "auxiliares"

**Resultado final:**
- Recupero ~11h/semana → dedicadas a features reales, arquitectura, decisiones
- Calidad de código ↑ (más reviews, menos errores humanos)
- Knowledge transfer ↑ (documentación clara desde inicio)
- Stress en on-call ↓ (debugging más rápido)

---

### 7.5 Cierre: Tu Posición & Siguiente Paso (2-3 min)

**¿Dónde estoy yo en la escala?**
- Nivel 4-4.5 (Advanced daily user, cercano a Expert)
- Arriba del percentil 75-80 de developers globales
- Pero **no es un gifted**, es por "multi-modelo + validación + hacerlo todos los días"

**¿Dónde podrías estar tú?**
- Si eres Nivel 1-2 → Nivel 3-4 en 1-2 meses de uso diario + educación
- Si eres Nivel 3 → Nivel 4 en 2-3 meses con estrategia clara + multi-modelo

**Siguiente paso después de esta charla:**
- Encuesta: ¿En qué nivel estás hoy?
- Charla 2 (Cerebro Digital): Cómo construir tu propio "segundo cerebro"
- Charla 3 (RAG): Cómo hacer que IA acceda a TUS documentos/contexto

---

## 8. PREGUNTAS DE DISCUSIÓN (POR SECCIÓN)

### Después de "Mecanismo 1" (Selección por Productividad)
- "¿Has notado que alguien en tu equipo produce más rápido? ¿Cómo lo hace?"
- "¿Qué pasaría si tu competidor interno uso IA y tú no?"

### Después de Caso Real #1 (Debugging)
- "¿Cuánto tiempo gastas tú en debugging cada semana?"
- "¿Qué herramientas usas hoy para acelerar diagnosis?"

### Después de "Limitaciones TCS"
- "¿Cuál es tu mayor limitación hoy para usar IA?"
- "¿Has intentado algo y te lo bloqueó? Cuéntame."

### Final (Cierre)
- "¿En qué nivel te ves tú hoy? ¿Dónde quieres estar en 3 meses?"

---

## 9. NOTAS PARA LA DEMO EN VIVO

**Preparativos técnicos:**
- [ ] Lleva VSCode con GitHub Copilot activo
- [ ] Ten una query SQL real (o anónimizada) lista para refactorizar
- [ ] Prepara logs de error reales de Glue (puedes anonimizar)
- [ ] Abre Claude/ChatGPT en segundo monitor
- [ ] Zoom o compartir pantalla funcionando
- [ ] Copilot-365 listo si quieres mostrar búsqueda interna

**Flujo de demo:**
1. **Paso 1:** Paste de logs en Claude + respuesta en vivo
2. **Paso 2:** Refactorización SQL en VSCode con Copilot
3. **Paso 3:** Multi-modelo validation (Claude + ChatGPT mismo problema)
4. Cada demo ≤ 3 minutos

---

## 10. VACÍOS CONOCIDOS (A COMPLETAR)

Estos vacíos se llenarán con feedback de participantes o futuras conversaciones:

- [ ] Casos de uso específicos de Copilot 365 más allá del agente de gobierno de IA
- [ ] Anécdotas de impacto emocional (cuándo fue el "aha moment" que viste que IA era útil)
- [ ] Errores que cometiste con IA (y qué aprendiste)
- [ ] Qué certificación IA consideras relevante para tu perfil
- [ ] Cómo enseñar a otros a usar IA (si eso va en futuras charlas)

---

## 11. SEGUNDA PARTE (GUIÓN): CASOS DE USO Y DEMOSTRACIONES (~30 MIN)

> **Propósito:** completar los ~20 min de la PPT con casos de uso y demos en vivo.
> **Principio rector:** todo se demuestra SOLO con lo aprobado en equipos TCS —
> **VSCode + GitHub Copilot** y **Copilot 365 (licencia básica)**.
> **Mensaje al inicio del bloque:** *"Todo lo que les voy a mostrar lo pueden hacer
> hoy en su equipo, sin pedir permisos ni instalar nada."*

### 11.1 Contexto de licencias (para el discurso, no para la diapositiva)

| Entorno | Copilot 365 | Agentes |
|---|---|---|
| **Banco (Bancolombia)** | Licencia completa | ✅ Puede crear agentes de Copilot 365 |
| **TCS (equipo de trabajo)** | Licencia básica | ❌ Sin agentes |

- Con la licencia **básica** alcanza para el 80% de los casos (chat, resúmenes,
  borradores, chat con documento).
- Los agentes son la evolución, no la puerta de entrada → no mostrarlos en la demo.
- Frase de transición: *"Los agents son para cuando ya domines el básico; no los
  necesitas para empezar a ser 2-3x más productivo."*

### 11.2 Diapositiva guía (lámina 2 de la PPT)

- Título: **"Lo que vamos a ver"** · etiqueta **AGENDA**
- Tres tarjetas con los bloques y su duración:
  1. **Casos de uso con evidencia** (8-10 min)
  2. **Demo en vivo · VSCode + GitHub Copilot** (10-12 min)
  3. **Demo en vivo · Copilot 365** (8-10 min)

---

### 11.3 BLOQUE 1 — Casos de uso con evidencia (8-10 min)

**Formato:** sin demo en vivo. Capturas/grabaciones previas (plan B de toda la charla).
Cada caso sigue el patrón **ANTES → AHORA → herramienta → mensaje**.

**Caso 1 — Debugging Glue (2h → 15 min)**
- Evidencia: captura de logs de CloudWatch + ventana de Claude/Copilot Chat con el diagnóstico.
- Mensaje: *"La IA no escribe la solución, te dice dónde mirar."*

**Caso 2 — Refactorización SQL 200 líneas → CTEs (4-5h → 30 min)**
- Evidencia: captura antes/después + verificación por COUNT (Athena).
- Mensaje: *"IA para pensar mejor, no solo para teclear menos."*

**Caso 3 — Documentación / runbook (1h → 15 min)**
- Evidencia: doc generada por IA y revisada.
- Mensaje: *"El conocimiento se transfiere porque documentar dejó de doler."*

> **Regla:** máximo 1 captura por caso. Si una demo falla en vivo, este bloque ya
> mostró la evidencia → la audiencia no se pierde.

---

### 11.4 BLOQUE 2 — Demo en vivo: VSCode + GitHub Copilot (10-12 min)

**Preparación previa en el equipo TCS (hacer ANTES de la charla):**
- [ ] Logs de error reales **anonimizados** en archivo de texto plano (no imagen).
- [ ] Query SQL larga lista para refactorizar (en un `.sql` abierto en VSCode).
- [ ] Script Python/PowerShell corto para refactorizar o generar pruebas.
- [ ] `$env:AWS_PAGER=""` cargado si vas a tocar AWS CLI.
- [ ] Grabación de respaldo de cada paso (por si falla el live).

**Secuencia (cada paso ≤ 2 min):**

1. **Paste + Explain (diagnóstico)**
   - Prompt exacto: *"Explica la causa raíz de este error y qué debo verificar primero. Ignora el ruido del stack."*
   - Pega el log anonimizado → Copilot Chat identifica la línea real.
2. **Refactorización asistida**
   - Prompt exacto: *"Refactoriza esta query en CTEs sin cambiar el resultado. Enlista qué asumes."*
   - Copilot propone → revisa línea por línea → ejecuta y compara COUNT.
3. **Generación de pruebas o snippet**
   - Prompt exacto: *"Genera una prueba unitaria para esta función cubriendo el caso vacío y el caso normal."*
4. **ANTI-DEMO (el momento más memorable)**
   - Prompt exacto: *"Revisa esta respuesta y dime si hay algo incorrecto."*
   - Mostrar una respuesta "casi correcta" de Copilot (con un error sutil) y cómo la detectas/validas.
   - Mensaje: *"La IA se equivoca rápido; nosotros debemos validar más rápido."*

**Mensaje de cierre del bloque:** *"Copilot no reemplaza tu criterio, multiplica tu
velocidad. El que decide sigues siendo tú."*

---

### 11.5 BLOQUE 3 — Demo en vivo: Copilot 365 básico (8-10 min)

**Preparación previa:**
- [ ] 1 correo largo (anonimizado) en el buzón para resumir.
- [ ] 1 documento interno (PDF/Word) en OneDrive para el "chat con documento".
- [ ] Notas/viñetas para generar un borrador de correo.
- [ ] Grabación de respaldo por si falla el live o la licencia básica no tiene una opción.

**Secuencia (cada paso ≤ 2 min):**

1. **Resumir un correo largo**
   - Prompt exacto: *"Resume este correo en 3 viñetas: qué se pide, para cuándo y quién es el responsable."*
2. **Chat con documento**
   - Adjuntar el PDF interno → Prompt: *"¿Cuál es el procedimiento para X y en qué página/sección aparece?"*
   - Pedir citas: *"Cita de dónde sacaste esa respuesta."*
3. **Borrador de correo a partir de viñetas**
   - Prompt exacto: *"Convierte estas notas en un correo formal y breve, en tono corporativo."*

**Limitación a manejar en vivo:** si la licencia básica no permite alguna opción
(agentes, connectors), mencionarlo con naturalidad y seguir con lo que sí funciona.
Frase de transición: *"Eso requiere la licencia completa del banco; con lo básico
ya cubrimos lo que se usa todos los días."*

---

### 11.6 CIERRE (3 min)

**Diapositiva o cierre hablado — tabla "qué tienes hoy":**

| Herramienta | Disponible en TCS | Para qué |
|---|---|---|
| VSCode + GitHub Copilot | ✅ | Código, debugging, refactor, pruebas |
| Copilot 365 (básico) | ✅ | Resúmenes, correos, chat con documentos |
| Copilot 365 (agentes) | ⚠️ Solo en banco | Automatización especializada |

**Mensaje final del bloque:**
*"Con lo que ya tienen instalado pueden cubrir el 80% de las tareas repetitivas.
La barrera no es el permiso: es la decisión de empezar hoy."*

---

### 11.7 CHECKLIST DE PREPARACIÓN (TODO antes de la charla)

- [ ] Logs anonimizados (texto plano) para el demo de Copilot.
- [ ] Query SQL original + versión CTE lista.
- [ ] Script corto (Python/PowerShell) para refactor/pruebas.
- [ ] 1 correo largo anonimizado (Copilot 365).
- [ ] 1 documento interno para "chat con documento".
- [ ] **Capturas/grabaciones grabadas** de los 3 bloques como plan B.
- [ ] Prompts del libreto copiados en un bloc de notas (para copiar/pegar, no improvisar).
- [ ] Probar las demos en el equipo TCS real, en sesión de ensayo.

---

## 📝 METADATA DEL DOCUMENTO

- **Versión:** 1.1 (añadida sección 11: guión de casos de uso y demos)
- **Fuentes:** Claude, ChatGPT, Gemini, Copilot 365 + web research (DX, JetBrains, McKinsey, Federal Reserve, 2026)
- **Actualización:** 2026-08-05
- **Mantenedor:** Daniel (dapatino_cib @ Bancolombia)
- **Objetivo:** Fuente única de verdad para todas las conversaciones futuras, presentación "Despertemos que nos dejó el bus"
- **Compartible:** Sí, usa datos públicos y anónimiza datos sensibles

---

*Fin del documento consolidado*
