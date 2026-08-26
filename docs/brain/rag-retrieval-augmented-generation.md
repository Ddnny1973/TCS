---
title: "Charla 3: RAG (Retrieval-Augmented Generation)"
type: presentation
app: TCS
repo: TCS
tags: [charla-3, presentacion, rag, llm, generacion, contexto]
related:
  - "[[_index]]"
  - "[[despertemos-que-nos-dejo-el-bus]]"
  - "[[cerebros-digitales]]"
updated: 2026-08-26
owner: EQUIPO
---

# RAG (Retrieval-Augmented Generation)

## Resumen ejecutivo

Charla técnica sobre **RAG: cómo conectar una base de conocimiento con un LLM** para generar respuestas contextuales, precisas y trazables.

**Duración:** 60 minutos  
**Audiencia:** Desarrolladores, data scientists, equipos de IA/ML  
**Objetivo:** Explicar pipeline RAG + mostrar integración con Cerebro Digital  
**Prerequisitos:** Charla 2 (Cerebros Digitales) recomendada; Charla 1 (Despertemos) útil

---

## Problema que resuelve RAG

### Sin RAG:
```
Usuario: "¿Cuál es la arquitectura de ARKIA?"
LLM: "Puedo intentar, pero solo conozco lo que me dijiste en esta conversación o lo que hay en mis datos de entrenamiento (2025-06)."
→ Resultado: información genérica, no contextual, potencialmente desactualizada
```

### Con RAG:
```
Usuario: "¿Cuál es la arquitectura de ARKIA?"
Sistema: 
  1. Busca: "¿Cuál doc tiene ARKIA?"
  2. Recupera: docs/brain/arkia-vision.md
  3. Pasa al LLM: "Contexto: [contenido de arkia-vision.md]. Pregunta: ..."
  4. LLM genera: respuesta contextual + trazable a fuente
→ Resultado: información precisa, actualizada, con referencia
```

---

## ¿Qué es RAG?

**RAG = Retrieval-Augmented Generation**

Proceso de 4 pasos:
1. **Ingesta**: Documenta → índice/almacenamiento
2. **Recuperación**: Consulta usuario → búsqueda de docs relevantes
3. **Aumentación**: Docs encontrados + consulta → prompt para LLM
4. **Generación**: LLM → respuesta contextual

```
┌─────────────┐
│   Usuario   │ "¿Cuál es...?"
└──────┬──────┘
       │
       ▼
┌─────────────────────┐
│  Recuperación       │ ← Buscar docs relevantes
│  (embedding/keyword)│
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│  Contexto + Prompt  │ ← Combinar: docs + pregunta
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│   LLM (Generación)  │ ← Claude, GPT, etc.
└──────┬──────────────┘
       │
       ▼
┌──────────────────────┐
│   Respuesta contextual│ ← Con referencias
└──────────────────────┘
```

---

## Componentes del pipeline

### 1. Ingesta de documentos
- **Input:** Archivos (Markdown, PDF, JSON, etc.)
- **Procesamiento:** Parsing, limpieza, segmentación en chunks
- **Almacenamiento:** Base de datos (vectorial, relacional o hybrid)
- **Ejemplo:** `docs/brain/` en Cerebro Digital → indexar archivos Markdown

### 2. Recuperación
**Estrategias:**
- **Keyword search:** BM25, búsqueda por palabras clave (determinista)
- **Semantic search:** Embeddings + similitud coseno (fuzzy)
- **Hybrid:** Ambos combinados

**Ventaja Cerebro Digital:**
- Ya tienes estructura explícita (wikilinks, frontmatter)
- Puedes combinar búsqueda determinista (grafo) con semántica (embeddings)

### 3. Ranking y contexto
- Seleccionar top-K documentos más relevantes
- Evitar context overflow (limitar tokens de entrada)
- Mantener orden/coherencia de documentos

### 4. Generación
- Prompt engineering: cómo combinar contexto + pregunta
- Control de salida: formato, longitud, tono
- Post-procesamiento: agregar referencias, validar respuesta

---

## Herramientas populares

| Herramienta | Uso | Ventaja | Desventaja |
|---|---|---|---|
| **LangChain** | Framework RAG Python | Modular, soporta muchos LLMs | Curva aprendizaje |
| **LlamaIndex** | Indexación y recuperación | Optimizado para documentos | Menos flexible |
| **ChromaDB** | Vector DB ligero | Fácil de setup | Limitado a búsqueda semántica |
| **Pinecone** | Vector DB cloud | Escalable, managed | Costo |
| **Weaviate** | Vector DB open source | Flexible | Self-hosted |
| **Custom (Python)** | Implementación casera | Control total | Mantenimiento |

**Recomendación TCS:** Empezar con LangChain + ChromaDB o embeddings locales (no pagar nada).

---

## Arquitectura RAG + Cerebro Digital

**Nuestro caso (TCS):**

```
Cerebro Digital (docs/brain/)
    │
    ├─ _index.md
    ├─ despertemos-que-nos-dejo-el-bus.md
    ├─ cerebros-digitales.md
    └─ rag-retrieval-augmented-generation.md
            │
            ▼ (Ingesta)
    ┌─────────────────────────┐
    │  Indexador (MCP o local)│
    └──────────┬──────────────┘
               │
               ▼ (Almacenamiento)
    ┌──────────────────────────────┐
    │  Vector Store (ChromaDB, etc)│
    │  + Metadata (tags, related)  │
    └──────────┬───────────────────┘
               │
        ┌──────┴──────┐
        │             │
    (Keyword)    (Semantic)
        │             │
        └──────┬──────┘
               │
               ▼ (Recuperación)
    Docs relevantes seleccionados
               │
               ▼
    Contexto + Prompt para LLM
               │
               ▼
    LLM (Claude, GPT, etc.)
               │
               ▼
    Respuesta contextual con referencias
```

---

## Casos de uso en TCS

1. **Asistente de arquitectura:**
   - "¿Cuáles son los componentes de ARKIA?"
   - Consulta cerebro de ARKIA → respuesta precisa

2. **Búsqueda de precedentes:**
   - "¿Hay algún job de Glue parecido a lo que quiero hacer?"
   - Recupera ejemplos de CLD0014001 → con contexto de cluster

3. **Q&A sobre documentación:**
   - "¿Cuáles son los requisitos de API Gateway?"
   - Recupera `docs/brain/api-gateway.md` → respuesta estructurada

4. **Generación de código con contexto:**
   - "Genera un job Glue que haga X"
   - Contexto: ejemplos previos, mejores prácticas → código coherente

---

## Ventajas y tradeoffs

| Aspecto | Ventaja | Desventaja |
|---|---|---|
| **Precisión** | Alto (con buena recuperación) | Depende de calidad de docs |
| **Costo** | Bajo si es local | Alto si usas APIs cloud |
| **Latencia** | Medio (búsqueda + generación) | No es real-time |
| **Mantenimiento** | Docs actualizables, versionadas | Sincronización con LLM knowledge cutoff |
| **Escalabilidad** | Excelente (indexar millones de docs) | Gestión de índices puede ser compleja |
| **Trazabilidad** | Excelente (referencias claras) | LLM puede alucinar fuera del contexto |

---

## Siguientes pasos (roadmap)

### Corto plazo (semanas):
- [ ] Completar contenido de Charla 3 (diapositivas)
- [ ] Crear ejemplos de código (Python + LangChain)
- [ ] Preparar demo en vivo (query Cerebro Digital con RAG)

### Mediano plazo (meses):
- [ ] Implementar RAG local para TCS (MVP)
- [ ] Integrar MCP-cerebro-digital con LangChain
- [ ] Ensayar con grupo piloto (feedback)

### Largo plazo (semestres):
- [ ] Productivizar: API RAG, dashboard
- [ ] Capacitación a equipos
- [ ] Aplicar a otros dominios (ARKIA, CloudCenter, etc.)

---

## Preguntas frecuentes (FAQ)

**¿RAG reemplaza fine-tuning?**
- No. Fine-tuning = cambiar pesos del modelo. RAG = inyectar contexto externo.
- Complementarios: puedes combinar ambos.

**¿Cuál es el límite de contexto?**
- Claude: 200K tokens (~150K palabras)
- GPT-4: 8K/32K/128K tokens
- Importante: no abuses, rankea bien los docs

**¿Qué pasa si la respuesta es "alucina" (inventa)?**
- Siempre valida. Pide al LLM citas explícitas.
- Con buena recuperación, disminuye mucho.

**¿Puedo usar RAG sin LLM cloud?**
- Sí. Usa Ollama, Mistral local, LLama2.
- Perdés capacidad pero ganas privacidad/costo.

---

**Estado:** En construcción (framework listo, contenido en progreso)  
**Versión:** 0.1 (draft)  
**Última revisión:** 2026-08-26

---

## Notas para el presentador

- No aprender RAG es no aprender el futuro de LLMs
- La charla es técnica pero accesible (evitar matemática, enfocarse en aplicación)
- Demos en vivo son críticas: mostrar query real, recuperación, respuesta
- Conexión clara: Charla 1 (motivación) → Charla 2 (estructura) → Charla 3 (aplicación)
