---
title: "Charla 2: Cerebros Digitales"
type: presentation
app: TCS
repo: TCS
tags: [charla-2, presentacion, metodologia, cerebro-digital, markdown, git]
related:
  - "[[_index]]"
  - "[[despertemos-que-nos-dejo-el-bus]]"
  - "[[rag-retrieval-augmented-generation]]"
  - "C:/Users/EQUIPO/Mi unidad/Repos/digital-brain/docs/brain/_index.md"
updated: 2026-08-26
owner: EQUIPO
---

# Cerebros Digitales

## Resumen ejecutivo

Charla técnica que enseña **cómo construir un "segundo cerebro" personal** usando Markdown, Git y una metodología estructurada de cerebro digital. 

**Duración:** 60 minutos  
**Audiencia:** Desarrolladores, arquitectos, personas familiarizadas con Git  
**Objetivo:** Enseñar metodología práctica + mostrar caso de uso real  
**Prerequisito:** Charla 1 (Despertemos) recomendada pero no obligatoria

---

## Estructura de la presentación

### Parte 1: ¿Qué es un Cerebro Digital?

**Definición operativa:**
- Base de conocimiento estructurada en Markdown, versionada con Git
- No es Confluence, no es Obsidian en la nube, no es RAG puro
- Es un **grafo de conocimiento explícito** (wikilinks) con metadatos YAML

**Por qué lo necesitas:**
- LLMs tienen límite de contexto (memoria de conversación)
- Cada pregunta nueva = perder contexto anterior
- Solución: conocimiento estructurado, recuperable, sin depender de semántica fuzzy

**Diferencia con RAG:**
- RAG tradicional: búsqueda semántica (embeddings) + generación
- Cerebro Digital: búsqueda determinista (grafo) + generación
- Híbrido: ambos (determinista para precisión, semántica para flexibilidad)

### Parte 2: Metodología — Estructura estándar

```
docs/brain/
  _index.md          ← Hub: qué es el repo, mapa de contenido
  <tema-1>.md        ← Concepto 1 (componente, proceso, decisión, etc.)
  <tema-2>.md        ← Concepto 2
  ...
```

**Frontmatter obligatorio (YAML):**
```yaml
---
title: "Nombre del concepto"
type: hub | component | process | decision | howto | infra
app: <aplicación/dominio>
repo: <nombre repo>
tags: [tag1, tag2]
related:
  - "[[otro-archivo]]"          # enlace local
  - "../otro-repo/docs/brain/_index.md"  # enlace externo
updated: <YYYY-MM-DD>
owner: <usuario/equipo>
---
```

**Contenido:**
- Cada archivo = un concepto (evitar mezclar temas)
- Máximo 500 líneas (si crece, partir en 2 archivos)
- Uso de enlaces explícitos (wikilinks `[[archivo]]`)
- Tablas, listas, código — lo que sea comprensible

### Parte 3: Herramientas

**Mínimas (obligatorias):**
- Editor de texto (VS Code, Vim, etc.)
- Git (control de versiones)
- Markdown (formato)

**Opcionales (mejoran experiencia):**
- Obsidian (visualización de grafo + navegación)
- MCP local (indexa cerebros, permite consultas semánticas)
- GitHub (para compartir, visibilidad pública)

### Parte 4: Caso de uso real

**Mi cerebro digital en este repo (TCS):**
- Documenta las 3 charlas (Despertemos, Cerebros Digitales, RAG)
- Enlaza con cerebro maestro global (`Conocimiento/_index.md`)
- Cada charla = archivo en `docs/brain/`

**Ventajas demostradas:**
- Agentes de IA navegaban el cerebro sin confusión (grafo explícito)
- Mantenimiento fácil (todo en Markdown, versionado)
- Reutilizable: la metodología se copia a cualquier repo

### Parte 5: De aquí a RAG

- Cerebro Digital (Charla 2) = conocimiento estructurado
- RAG (Charla 3) = cómo conectar ese conocimiento con LLMs
- Juntos: sistema completo de contexto persistente + generación inteligente

---

## Materiales

- **Presentación:** `Presentacion-Cerebros-Digitales-v3.pptx` (USAR ESTA)
- **Guión detallado:** `guion-cerebros-digitales-v3.md`
- **Recursos:**
  - `grafo-fondo.png` — Imagen visual del grafo de conocimiento
  - `crear_pptx.py` — Script para generar/iterar presentación

---

## Puntos clave a comunicar

1. **El contexto estructurado es más eficiente que la búsqueda semántica.**
   - No necesitas embeddings para todo
   - Grafo explícito = trazabilidad, determinismo, menos tokens

2. **Git + Markdown = suficiente para control de versiones + colaboración.**
   - No necesitas herramientas corporativas caras
   - Un repo puede ser compartido, auditado, mergeado

3. **Escalabilidad del método:**
   - Aplicable a equipos (múltiples repos, un cerebro maestro)
   - Aplicable a empresas (cada proyecto con su cerebro, hub central)

4. **Conexión a Charla 3 (RAG):**
   - "¿Cómo consulto esto con un LLM?"
   - "¿Cómo combino estructura (Cerebro) con generación (RAG)?"

---

## Notas técnicas

- Assume: audiencia familiarizada con Git, Markdown
- Código: ejemplos de frontmatter, wikilinks, navegación
- Demos en vivo: abrir VS Code, mostrar estructura, editar un archivo, git commit
- Evitar: exceso de abstracción, demasiado jargón de bases de datos

---

## Dificultad esperada

- Fácil: conceptos generales, YAML básico
- Medio: enlaces wikilink, nombrado de archivos, convenciones
- Difícil (opcional): integrar MCP, indexación semántica

---

**Estado:** Listo para presentar  
**Versión:** v3  
**Última revisión:** 2026-08-26
