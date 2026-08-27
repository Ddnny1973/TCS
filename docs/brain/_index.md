---
title: "Cerebro digital — TCS: Trilogía de Charlas IA"
type: hub
app: TCS
repo: TCS
tags: [tcs, charlas, ia, presentaciones, cerebro-digital, rag]
related:
  - "[[despertemos-que-nos-dejo-el-bus]]"
  - "[[cerebros-digitales]]"
  - "[[rag-retrieval-augmented-generation]]"
  - "C:/Users/EQUIPO/Mi unidad/ReposPersonal/Conocimiento/docs/brain/_index.md"
updated: 2026-08-27
owner: EQUIPO (Arquitecto IA, TCS)
---

# Cerebro digital — TCS

## Qué es TCS

**TCS** es un programa de **charlas y presentaciones sobre IA** dirigidas a empleados de Bancolombia que deseen profundizar en cómo aprovechar herramientas de inteligencia artificial en su día a día, con enfoque en contexto persistente, bases de conocimiento y generación aumentada por recuperación (RAG).

El programa se compone de **una trilogía de charlas conectadas**:

1. **Charla 1: Despertemos, que nos dejó el bus** — Motivación y aplicación práctica de IA
2. **Charla 2: Cerebros Digitales** — Cómo construir un "segundo cerebro" personal
3. **Charla 3: RAG** — Conectar conocimiento con modelos de lenguaje

Cada charla tiene:
- Presentación visual (.pptx)
- Guión/libreto (Markdown)
- Material de apoyo y ejemplos
- Recursos técnicos (scripts, referencias)

## Ubicación física

- **Local:** `C:\Users\EQUIPO\Mi unidad\ReposPersonal\TCS\`
- **Remote:** https://github.com/Ddnny1973/TCS.git
- **Rama:** main

Subdirectorio: `Charlas-IA-Presentaciones/` contiene las 3 charlas + `_recursos/`.

## Mapa de contenido

| Charla | Archivo Cerebro | Presentación | Guión | Tema |
|--------|-----------------|--------------|-------|------|
| **1. Despertemos** | [[despertemos-que-nos-dejo-el-bus]] | `01-Despertemos-Que-Nos-Dejo-El-Bus/Despertemos_que_nos_dejo_el_bus_animada.pptx` | `libreto-presentacion-ia-consolidado.md` | Motivación + aplicación IA en TCS |
| **2. Cerebros Digitales** | [[cerebros-digitales]] | `02-Cerebros-Digitales/Presentacion-Cerebros-Digitales-v3.pptx` | `guion-cerebros-digitales-v3.md` | Metodología + implementación |
| **3. RAG** | [[rag-retrieval-augmented-generation]] | `03-RAG/Presentacion-RAG-v1.pptx` ✅ | `guion-rag-v1.md` ✅ | RAG: arquitectura, ingesta, consulta, guardrails |

---

## Estado de Charla 3 (RAG) — Sesión 2026-08-27

### ✅ Completado
- **Presentación:** `Presentacion-RAG-v1.pptx` (10 slides, visual bugs fixed)
- **Guión:** `guion-rag-v1.md` (45 min, single-bullet format, speaker notes)
- **Corpus demo:** `demo-corpus.md` (4 KB, 25 chunks ingested & indexed in pgvector)
- **Ingestion Pipeline (Flujo A):** `flujo-a-rag-ingesta-v2.json` (✅ WORKING — 25/25 chunks verified)
  - End-to-end: Webhook → Parse → Chunk (400 chars, 80-char overlap) → Embed (ocr:5000) → pgvector INSERT
  - Fixes applied: Array wrapping, SQL type casting, timeout extended to 120s
- **Ingestion UI:** `formulario-ingesta.html` (✅ WORKING — tested with demo-corpus.md)
- **Query UI (Frontend):** `formulario-consulta.html` (✅ COMPLETE — chat interface ready)
- **Test Cases:** `demo-qa.md` (10 cases defined, awaiting Flujo B)
- **Database Setup:** `setup-pgvector.sql` (✅ EXECUTED — schema, HNSW index, debug view)

### 🔧 In Progress / Debugging
- **Query Pipeline (Flujo B):** `flujo-b-rag-consulta.json`
  - **Status:** 80% complete, critical data flow issue
  - **Blocker:** Query field lost between "Embed Query" (returns only embedding) and "Preparar Vector Query" (needs query for prompt builder)
  - **Error:** `TypeError: Cannot read properties of undefined (reading 'query')`
  - **Next fix:** Modify Embed Query HTTP node to preserve query in output alongside embedding
  - **Architecture:** Webhook → Parse Query → Embed Query → Prep Vector → pgvector cosine search (top-5) → Prompt Builder + Gemini → Summary (response + sources)

### 📋 Pending Validation
- Execute all 10 demo-qa.md test cases once Flujo B fixed
- Verify source attribution in chat responses
- Measure query latency (<5s requirement)
- End-to-end rehearsal with live demo

---

## Conceptos clave

### Despertemos, que nos dejó el bus
**Objetivo:** Inspirar a empleados de TCS a explorar herramientas de IA dentro de limitaciones empresariales.

**Temas:**
- Mi forma de usar IA en el día a día (Copilot, ChatGPT, Gemini, Claude)
- Limitaciones de permisos en TCS y cómo sortearlas
- Casos de uso reales y herramientas prácticas
- Por qué el contexto (RAM, memoria de conversación) es crítico

**Audiencia:** Empleados de TCS, equipos de arquitectura, desarrolladores.

### Cerebros Digitales
**Objetivo:** Enseñar cómo construir una base de conocimiento personal usando Markdown + Git.

**Temas:**
- Qué es un "cerebro digital" (vs. RAG tradicional)
- Metodología: frontmatter YAML, enlaces, grafo de conocimiento
- Herramientas: Git, Markdown, MCP local, Obsidian (opcional)
- Conexión con RAG: contexto estructurado para LLMs
- Ventaja: determinismo, trazabilidad, sin dependencia de índices semánticos

**Audiencia:** Desarrolladores, arquitectos, conocedores de Git.

### RAG (Retrieval-Augmented Generation)
**Objetivo:** Explicar cómo conectar un cerebro digital con LLMs para respuestas contextuales, precisas y trazables.

**Temas:**
- Qué es RAG: 11 pasos de pipeline (ingesta, consulta, generación, guardrails)
- Pipeline: Data Sources → Loader → Splitter → Embedding → Vector Store → Retriever → Reranker → Prompt Builder → LLM → Response + Citations
- Arquitectura TCS: distiluse embeddings (local, 512 dims) + pgvector (PostgreSQL) + Gemini 1.5 Flash + n8n (orquestador)
- Casos de uso: Q&A sobre ARKIA, precedentes CLD0014001, políticas internas, guías técnicas
- Guardrails: Input, Output, Audit Log, Access Control
- Ventajas vs. tradeoffs: precisión alta, actualización dinámica, trazabilidad, pero requiere infraestructura

**Demo en vivo:**
- Flujo A (Ingesta): sube `demo-corpus.md` → chunking + embedding → indexa en pgvector
- Flujo B (Consulta): pregunta libre → busca chunks similares → Gemini responde con fuentes
- Test cases: 10 casos de prueba en `demo-qa.md` validando precisión, trazabilidad, completitud

**Audiencia:** Desarrolladores, data scientists, equipos de IA/ML, arquitectos.

**Estado:** ✅ Charla 3 completada — presentación, guion, demo workflows, corpus y test cases listos

---

## Flujo pedagógico recomendado

```
Charla 1: Despertemos (45 min)
    ↓ Inspira a pensar en estructura de conocimiento
    
Charla 2: Cerebros Digitales (60 min)
    ↓ Enseña metodología práctica
    
Charla 3: RAG (60 min)
    ↓ Conecta todo: conocimiento + generación
    
Resultado: Empleado equipado para construir su propio sistema de contexto IA
```

---

## Referencias externas

### Cerebro maestro
- **Hub global:** `C:/Users/EQUIPO/Mi unidad/ReposPersonal/Conocimiento/docs/brain/_index.md`
- Coordina todos los proyectos personales y de trabajo

### Repos relacionados
- **digital-brain (investigación metodología):** `C:/Users/EQUIPO/Mi unidad/Repos/digital-brain/`
- **arkia-documentation (documentación arquitectura):** `C:/Users/EQUIPO/Mi unidad/Repos/arkia-documentation/`
  - Contiene plantilla metodología: `templates/digital-brain-methodology.md`
  - Cerebro: `docs/brain/_index.md`

### MCP asociado
- **mcp-cerebro-digital:** `C:/Users/EQUIPO/Mi unidad/ReposPersonal/mcp-cerebro-digital/server.py`
  - Servidor MCP que indexa cerebros digitales locales
  - Permite consultas sobre conocimiento almacenado

---

## Checklist de desarrollo

- [x] Crear estructura de carpetas (Charlas-IA-Presentaciones)
- [x] Copiar presentaciones (3 charlas)
- [x] Copiar guiones y material
- [x] Crear README maestro
- [x] Inicializar repo git + push a GitHub
- [x] Crear cerebro digital (este archivo)
- [x] Completar charla 3 (RAG) con contenido — Presentación + Guión + Demo Workflows + Corpus
- [x] Crear infraestructura de demo: pgvector + n8n workflows + HTML forms
- [x] Flujo A (Ingestion) funcional y probado ✅
- [ ] Flujo B (Query) — Fix data flow issue and test ✅
- [ ] Ejecutar 10 test cases de demo-qa.md
- [ ] Ensayar presentaciones con demo en vivo
- [ ] Recopilar feedback del auditorio
- [ ] Iterar sobre contenido

---

**Última actualización:** 2026-08-27  
**Responsable:** EQUIPO  
**Estado:** Charla 3 completada; Q&A demo awaiting Flujo B fix
