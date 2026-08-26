# Corpus de Demo — Trilogía Charlas IA TCS

Contenido consolidado de las 3 charlas para demostración del pipeline RAG.

---

## Charla 1: Despertemos, que nos dejó el bus

### Mi forma de usar IA en el día a día

Uso tres herramientas principales en mi trabajo diario:

**GitHub Copilot en VS Code** es mi asistente de código. Sirve para autocompletado inteligente, generación de boilerplate y refactoring. La ventaja es que funciona sin salir del editor.

**ChatGPT en el navegador** lo uso para búsqueda de precedentes, análisis de logs y generación de documentación. Tiene buen contexto de entrenamiento hasta junio 2024.

**Claude a través de Claude Web** es mi favorito para análisis complejos. Soporta más contexto que GPT-4 y es mejor con código Glue/Spark.

### Limitaciones en TCS y cómo sortearlas

El banco bloqueó acceso directo a ChatGPT por proxy corporativo. La solución fue usar:

- Navegadores alternativos: Firefox sin VPN corporativa en redes abiertas
- APIs públicas con acceso MCP local: documentación interna indexada localmente
- Herramientas open-source: Ollama en PC personal para LLMs sin dependencia cloud

### Casos de uso reales

**Búsqueda de precedentes**: "¿Hay algún job de Glue que procese CSV con columnas dinámicas?" → ChatGPT devuelve arquitecturas comunes + patrón PySpark que he usado.

**Análisis de logs**: Copiar error de CloudWatch → pegar en Claude → obtener diagnóstico + sugerencias de fix.

**Generación de documentación**: Prompt: "Documenta este archivo Terraform como si lo leyera alguien nuevo en infraestructura" → Claude genera guía legible.

### El contexto es crítico

El límite real no es la capacidad del LLM sino la capacidad de recordar contexto. Cada conversación nueva empieza de cero. Si le pregunto al LLM "¿cuál es el cliente ID en ARKIA?" una segunda vez, no se acuerda de la respuesta anterior.

Esto lleva a repetir contexto constantemente: describir la arquitectura, el modelo de datos, las restricciones. El desperdicio de tiempo es exponencial con proyectos complejos.

---

## Charla 2: Cerebros Digitales

### Qué es un Cerebro Digital

Un cerebro digital es una **base de conocimiento estructurada en Markdown, versionada con Git**.

No es Confluence, no es Obsidian en la nube, no es RAG puro. Es un **grafo de conocimiento explícito** donde cada archivo representa un concepto y los enlaces (wikilinks) conectan conceptos relacionados.

**Diferencia con RAG tradicional:**
- RAG: búsqueda semántica (embeddings) + generación
- Cerebro Digital: búsqueda determinista (grafo de enlaces) + generación
- Híbrido (lo ideal): ambos — determinista para precisión, semántico para flexibilidad

### Metodología: estructura estándar

```
docs/brain/
  _index.md          ← Hub central del cerebro
  arquitectura.md    ← Concepto 1
  componentes.md     ← Concepto 2
  procesos.md        ← Concepto 3
  decisiones.md      ← Concepto 4
```

**Frontmatter obligatorio (YAML):**
```yaml
---
title: "Arquitectura ARKIA"
type: core
tags: [arkia, infraestructura, componentes]
related:
  - "[[componentes]]"
  - "[[api-gateway]]"
updated: 2026-08-26
owner: EQUIPO
---
```

### Ventajas del Cerebro Digital

**Determinismo**: No depende de embeddings fuzzy. Dos archivos están relacionados si hay un wikilink explícito.

**Trazabilidad**: Sabes exactamente de dónde proviene cada información. Git te da el historial completo.

**Escalabilidad**: Un Cerebro Digital con 500 conceptos sigue siendo eficiente. Los embeddings tradicionales se degradan con corpus grandes.

**Actualización sin re-indexación**: Si cambias un documento, los cambios están disponibles inmediatamente en el próximo pull. No necesitas reentrenar modelos.

### Ciclo de vida de un concepto

1. **Ideación**: Surge un tema nuevo (ej: "cómo funciona el Glue job de plexorevision")
2. **Documentación**: Se crea `plexorevision.md` con frontmatter + contenido
3. **Linkeo**: Se agrega `[[plexorevision]]` en archivos relacionados (`cloudcenter.md`, `jobs-batch.md`)
4. **PR + Revisión**: El cambio pasa por code review (humano + Copilot)
5. **Merge**: El documento vive en `trunk`
6. **Consumo**: El LLM puede acceder a `plexorevision.md` en consultas relevantes

---

## Charla 3: RAG (Retrieval-Augmented Generation)

### El problema sin RAG

```
Usuario: "¿Cuál es la arquitectura de ARKIA?"
LLM sin contexto: "ARKIA es un sistema que típicamente usa microservicios..."
                   (respuesta genérica, potencialmente incorrecta)
```

Con RAG:
```
Usuario: "¿Cuál es la arquitectura de ARKIA?"
Sistema:
  1. Busca: "qué documento menciona ARKIA?"
  2. Recupera: docs/brain/arkia-vision.md (90% similitud)
  3. Pasa al LLM: "Contexto: [contenido de arkia-vision.md]. Pregunta: ¿cuál es..."
  4. LLM genera: "Según la documentación, ARKIA usa..." (preciso + trazable)
```

### Pipeline RAG: 11 pasos

**Fase de Ingesta (offline):**
1. **Data Sources**: archivos Markdown, PDFs, APIs
2. **Document Loader**: extrae texto limpio
3. **Text Splitter**: divide en chunks de ~512 tokens con overlap de 80 tokens
4. **Embedding Model**: convierte cada chunk a vector 512-dimensional (distiluse-base-multilingual)
5. **Vector Store**: almacena vector + contenido + metadata en pgvector

**Fase de Consulta (online):**
6. **Query Encoder**: pregunta del usuario → vector (MISMO modelo que paso 4)
7. **Retriever**: similitud coseno busca top-5 chunks más cercanos
8. **Reranker** (opcional): cross-encoder re-evalúa chunks en par (más preciso, más costo)
9. **Prompt Builder**: arma [sistema] + [chunks] + [pregunta]
10. **LLM**: genera respuesta (Claude, GPT-4, Gemini)
11. **Response + Citations**: respuesta con referencias a las fuentes

### Guardrails (capa transversal)

- **Input Guardrails**: filtrar queries dañinas, PII o fuera de scope
- **Output Guardrails**: validar respuesta anclada en docs (anti-alucinación)
- **Audit Log**: trazabilidad de qué se preguntó y qué documentos se usaron
- **Access Control**: quién puede consultar qué base de conocimiento

### Componentes de la arquitectura RAG en TCS

**Modelo de Embeddings**: distiluse-base-multilingual-cased-v2 (512 dims, local, sin costo de API)

**Vector Store**: PostgreSQL con extensión pgvector (está en Hetzner, no depende de servicios cloud)

**LLM Generativo**: Gemini 1.5 Flash (free tier, suficiente para la mayoría de consultas)

**Orquestador**: n8n en Hetzner (visual, sin código, fácil de iterar)

### Cuándo usar RAG

**Usar RAG cuando:**
- Tienes documentación interna que cambia frecuentemente
- El conocimiento es específico de tu dominio (ARKIA, CLD0014001, procesos internos)
- Necesitas trazabilidad: mostrar fuentes
- El corpus es grande (>10 MB de documentación)

**No usar RAG cuando:**
- La pregunta es genérica ("cómo se hace un for loop en Python")
- El LLM base ya sabe la respuesta (knowledge cutoff post-training)
- El problema es generación creativa, no recuperación

### Ventajas y tradeoffs de RAG

| Aspecto | Ventaja | Desventaja |
|---|---|---|
| **Precisión** | Alto (con buena recuperación) | Depende de calidad de docs |
| **Costo** | Bajo si es local | Alto si usas APIs cloud |
| **Actualización** | Instantánea (sin re-indexación) | Sincronización con LLM knowledge cutoff |
| **Mantenimiento** | Docs versionadas en Git | Necesita sincronización |
| **Escalabilidad** | Excelente (millones de docs) | Gestión de índices compleja |
| **Trazabilidad** | Excelente (referencias claras) | LLM puede alucinar fuera del contexto |

---

## Integración Trilogía

1. **Charla 1 (Despertemos)**: Motivación + contexto del problema
2. **Charla 2 (Cerebros Digitales)**: Solución: estructura el conocimiento
3. **Charla 3 (RAG)**: Conexión: consulta el conocimiento como si tuviera contexto

El flow completo: Inspiración → Organización → Aplicación
