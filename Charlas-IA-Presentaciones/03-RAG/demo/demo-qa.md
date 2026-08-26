# Demo Q&A — Casos de prueba para RAG

Preguntas y respuestas esperadas para validar que el pipeline funciona correctamente.

---

## Caso 1: Pregunta Técnica sobre Arquitectura

**Pregunta:**
```
¿Cuáles son los 11 pasos del pipeline RAG?
```

**Respuesta esperada:**
- Debe mencionar: Ingesta (pasos 1-5), Consulta (pasos 6-8), Generación y Guardrails (pasos 9-11)
- Debe incluir: Data Sources, Loader, Splitter, Embedding, Vector Store, Query Encoder, Retriever, Reranker, Prompt Builder, LLM, Response
- **Fuentes**: demo-corpus.md (sección "Pipeline RAG: 11 pasos")

---

## Caso 2: Pregunta sobre Diferencia Conceptual

**Pregunta:**
```
¿Cuál es la diferencia entre un Cerebro Digital y RAG tradicional?
```

**Respuesta esperada:**
- Cerebro Digital: búsqueda determinista (grafo de enlaces)
- RAG tradicional: búsqueda semántica (embeddings)
- Ideal: híbrido (determinista para precisión, semántico para flexibilidad)
- **Fuentes**: demo-corpus.md (sección "Qué es un Cerebro Digital")

---

## Caso 3: Pregunta sobre Limitaciones Empresariales

**Pregunta:**
```
¿Cuáles son las limitaciones de usar IA en TCS según la charla?
```

**Respuesta esperada:**
- Proxy corporativo bloquea ChatGPT directo
- VPN corporativa limita acceso a APIs externas
- Debe mencionar workarounds: navegadores alternativos, APIs públicas con MCP, open-source Ollama
- **Fuentes**: demo-corpus.md (sección "Limitaciones en TCS y cómo sortearlas")

---

## Caso 4: Pregunta sobre Casos de Uso Reales

**Pregunta:**
```
Dame un ejemplo de cómo se usa ChatGPT para búsqueda de precedentes en el trabajo diario
```

**Respuesta esperada:**
- Ejemplo: "¿Hay algún job de Glue que procese CSV con columnas dinámicas?"
- Resultado: precedentes + patrones PySpark
- Debe capturar el intent: resolver problemas reutilizando soluciones previas
- **Fuentes**: demo-corpus.md (sección "Casos de uso reales")

---

## Caso 5: Pregunta sobre Componentes de Implementación

**Pregunta:**
```
¿Qué modelo de embeddings se usa en la arquitectura RAG de TCS y por qué?
```

**Respuesta esperada:**
- Modelo: distiluse-base-multilingual-cased-v2
- Dimensiones: 512
- Ventajas: local (sin costo de API), multilingual, suficiente capacidad
- **Fuentes**: demo-corpus.md (sección "Componentes de la arquitectura RAG en TCS")

---

## Caso 6: Pregunta sobre Guardrails

**Pregunta:**
```
¿Qué son los Guardrails en un pipeline RAG y cuáles son los tipos?
```

**Respuesta esperada:**
- Definición: capa transversal que protege el pipeline
- Tipos: Input Guardrails, Output Guardrails, Audit Log, Access Control
- Debe explicar cada uno brevemente
- **Fuentes**: demo-corpus.md (sección "Guardrails (capa transversal)")

---

## Caso 7: Pregunta sobre Decisión de Usar RAG

**Pregunta:**
```
¿Cuándo NO debería usar RAG según la documentación?
```

**Respuesta esperada:**
- NO usar para preguntas genéricas (cómo hacer un for loop)
- NO usar si el LLM ya sabe la respuesta
- NO usar para generación creativa pura
- Debe contrastar con: cuándo SÍ usar (documentación interna, dominio específico, trazabilidad)
- **Fuentes**: demo-corpus.md (sección "Cuándo usar RAG")

---

## Caso 8: Pregunta sobre Ventajas del Cerebro Digital

**Pregunta:**
```
¿Cuál es la ventaja principal del Cerebro Digital sobre un sistema de documentación tradicional?
```

**Respuesta esperada:**
- Determinismo: no depende de embeddings fuzzy
- Trazabilidad: Git te da el historial
- Escalabilidad: eficiente con 500+ conceptos
- Actualización sin re-indexación
- **Fuentes**: demo-corpus.md (sección "Ventajas del Cerebro Digital")

---

## Caso 9: Pregunta sobre Contexto (el punto central de la trilogía)

**Pregunta:**
```
¿Por qué el contexto es crítico según la Charla 1?
```

**Respuesta esperada:**
- El límite real no es capacidad del LLM sino memoria de contexto
- Cada conversación nueva empieza de cero
- Lleva a repetir contexto constantemente
- Desperdiciar tiempo describiendo la misma arquitectura una y otra vez
- **Fuentes**: demo-corpus.md (sección "El contexto es crítico")

---

## Caso 10: Pregunta sobre Integración

**Pregunta:**
```
¿Cómo se conectan conceptualmente las 3 charlas de la trilogía?
```

**Respuesta esperada:**
- Charla 1: Motivación + problema del contexto
- Charla 2: Solución = estructura el conocimiento
- Charla 3: Conexión = consulta el conocimiento sin perder contexto
- Flow: Inspiración → Organización → Aplicación
- **Fuentes**: demo-corpus.md (sección "Integración Trilogía")

---

## Métricas de éxito para la demo

| Métrica | Criterio | Nota |
|---|---|---|
| **Relevancia** | Respuesta está en demo-corpus.md | No debe alucinar fuera del corpus |
| **Precisión** | Cita correctas la fuente | Debe poder verificarse |
| **Completitud** | Responde la pregunta sin recortes | No debe truncar información |
| **Latencia** | Respuesta en <5s | Tiempo aceptable para demo |
| **Trazabilidad** | Menciona de dónde viene la info | Crédito a las fuentes |

---

## Cómo validar cada caso

1. Ejecutar Flujo A: sube `demo-corpus.md`
2. Esperar confirmación: "✅ 15 chunks indexados de demo-corpus.md"
3. Ejecutar Flujo B: formulas la pregunta (casos 1-10)
4. Verificar:
   - ¿La respuesta es relevante?
   - ¿Menciona la fuente?
   - ¿Captura la idea correctamente?

---

## Notas para el presentador

- Si una pregunta falla: probablemente el chunk no fue recuperado. Verifica que el Flujo A completó correctamente.
- Si la respuesta es generic: aumenta `Top K` (parámetro en Flujo B) para recuperar más contexto.
- Si demoras mucho: puede ser latencia de Gemini. Tener respaldo: "Vean aquí la respuesta que debería dar..."
