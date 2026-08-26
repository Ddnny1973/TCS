# Guion de presentación — RAG: Retrieval-Augmented Generation (TCS–Bancolombia)

**Duración**: 45 minutos
**Formato**: charla técnica con demo en vivo en n8n
**Enfoque**: arquitectura real, cada componente explicado y demostrado
**Audiencia**: desarrolladores, data scientists, arquitectos TCS
**Prerequisito**: Charla 2 (Cerebros Digitales) recomendada
**Estado**: v1

---

## Instrucciones para el agente que genere el PPTX

- Usar el mismo sistema de diseño que `Presentacion-Cerebros-Digitales-v3.pptx`:
  fondo oscuro `0B0F1A`, paleta de acentos con un color dominante por diapositiva.
- Color de acento principal de esta presentación: **cian** `26C6DA` (evoca flujo
  de datos, conectividad, pipelines). Acento secundario: verde `4CAF50`.
- Cada diapositiva de arquitectura debe mostrar un **diagrama de pipeline** con
  el componente actual resaltado en cian y los anteriores/siguientes en gris,
  para que la audiencia siempre sepa dónde está en el flujo.
- Los bloques de código/ejemplo van en fuente monoespaciada sobre fondo ligeramente
  más claro (`1A2035`) con borde sutil.
- Diapositivas 5 y 6 son técnicamente densas — usar layout de **dos columnas**:
  izquierda para la teoría/definición, derecha para el ejemplo concreto.

---

## Esquema: 10 diapositivas en 45 min

| # | Diapositiva | Tiempo | Tipo |
|---|---|---|---|
| 1 | Portada | 2' | — |
| 2 | Conexión: dónde estamos | 3' | Recapitulación trilogía |
| 3 | El problema sin RAG | 3' | Motivación |
| 4 | ¿Qué es RAG? | 4' | Definición + diagrama general |
| 5 | Fase de Ingesta (pasos 1–5) | 8' | Técnica |
| 6 | Fase de Consulta (pasos 6–8) | 7' | Técnica |
| 7 | Generación y Guardrails (pasos 9–11) | 5' | Técnica |
| 8 | Demo en vivo: n8n | 8' | Demo |
| 9 | Cuándo usar RAG | 3' | Decisión |
| 10 | Cierre y siguientes pasos | 2' | — |

**Total**: 45'. La diapositiva 8 (demo) puede ajustarse ±2' según el ritmo.
Si el tiempo aprieta, la diapositiva 9 se puede resumir a 1' sin perder el hilo.
Las diapositivas 5, 6 y 7 no deben recortarse: son el núcleo técnico de la charla.

---

## Diapositiva 1 — Portada

**Título**: "RAG: cuando la IA conoce tu mundo"
**Subtítulo**: "Retrieval-Augmented Generation aplicado a TCS–Bancolombia"
**Nota de diseño**: Fondo con un diagrama abstracto de nodos y vectores (similar
al grafo de Cerebros Digitales pero con flechas de flujo, evocando un pipeline).
Overlay oscuro al 40% para que el título destaque.

**Discurso**:

"En la primera charla hablamos de por qué la IA nos importa. En la segunda,
construimos un lugar donde vive el conocimiento. Hoy vamos a ver cómo conectar
ese conocimiento con un modelo de lenguaje para que genere respuestas que
realmente saben de lo que hablan. Esto se llama RAG, y al final de esta hora
van a entender por qué es probablemente la técnica más importante del ecosistema
de LLMs hoy."

---

## Diapositiva 2 — Conexión: dónde estamos

**Contenido**:
- Charla 1: despertamos, las herramientas existen y están a nuestro alcance
- Charla 2: organizamos el conocimiento en un Cerebro Digital (Markdown + Git)
- Charla 3 (hoy): conectamos ese conocimiento con el LLM para respuestas precisas
- Sin RAG: el LLM es poderoso pero ciego a nuestro contexto específico
- Con RAG: el LLM + nuestro conocimiento = asistente que realmente nos conoce

**Nota de diseño**: 3 tarjetas horizontales, una por charla, con la tercera
(RAG) iluminada en cian y las anteriores en gris tenue. Debajo, una flecha
de flujo: Motivación → Estructura → Conexión.

**Discurso**:

"Hagamos memoria rápida. En la primera charla vimos que la IA está aquí y nos
podemos subir al bus. En la segunda, aprendimos a construir un segundo cerebro:
archivos Markdown, Git, frontmatter YAML. Hoy cerramos la trilogía: ¿de qué
sirve tener todo ese conocimiento ordenado si el LLM no puede acceder a él
cuando le preguntamos? RAG es el puente."

---

## Diapositiva 3 — El problema sin RAG

**Contenido**:
- Sin RAG → el LLM responde con entrenamiento general (corte: hace meses/años)
- "¿Cuál es la arquitectura de ARKIA?" → respuesta genérica, inventada o desactualizada
- "¿Hay algún Glue job parecido al que necesito?" → el LLM no sabe de CLD0014001
- El LLM no conoce tus proyectos, tus decisiones, tu contexto empresarial
- Contexto por conversación = workaround manual, frágil y costoso en tokens

**Nota de diseño**: Dos columnas — izquierda "Sin RAG" (ícono de LLM con venda
en los ojos, color rojo/naranja), derecha "Con RAG" (mismo ícono pero con docs
fluyendo hacia él, color cian). Frase ancla debajo: *"El LLM más poderoso del mundo
no sabe nada de tu empresa a menos que se lo cuentes."*

**Discurso**:

"Pregúntenle a cualquier LLM: '¿Cuál es la arquitectura de ARKIA?' Les va a
inventar algo convincente. No porque sea malo, sino porque esa información no
existe en sus datos de entrenamiento. El problema no es el modelo: es que el
modelo y nuestro conocimiento viven en mundos separados. RAG los conecta."

---

## Diapositiva 4 — ¿Qué es RAG?

**Contenido**:
- RAG = Retrieval-Augmented Generation (Generación Aumentada por Recuperación)
- Proceso de 4 pasos: Indexar → Recuperar → Aumentar → Generar
- No es fine-tuning (no cambia el modelo), no es solo un prompt largo
- Es inyectar contexto relevante justo antes de que el LLM responda
- Diagrama simplificado: Docs → Índice / Query → Búsqueda → Contexto + LLM → Respuesta

**Nota de diseño**: Diagrama de flujo central con 4 bloques grandes en cadena.
Colores progresivos: azul (indexar) → cian (recuperar) → verde (aumentar) →
blanco/cian brillante (generar). Simple, legible, sin texto adicional en la diap.
Todos los detalles van en el discurso.

**Discurso**:

"RAG tiene cuatro pasos. Primero: indexamos nuestros documentos, los convertimos
en una estructura que se puede buscar. Segundo: cuando llega una pregunta, buscamos
qué documentos son relevantes. Tercero: metemos esos documentos como contexto en
el prompt. Cuarto: el LLM genera una respuesta que tiene acceso a nuestro
conocimiento. Vamos a ver cada uno de estos pasos en detalle."

---

## Diapositiva 5 — Fase de Ingesta (pasos 1 a 5)

**Contenido**:
- Paso 1 — Data Sources: PDFs, Markdown, HTML, DBs, APIs — los documentos originales
- Paso 2 — Document Loader: parsea y extrae texto limpio de cada fuente
- Paso 3 — Text Splitter: divide en chunks (~512 tokens). El overlap (~50 tokens)
  evita perder contexto en la frontera entre fragmentos
- Paso 4 — Embedding Model: convierte cada chunk en un vector numérico.
  Ejemplo: "arquitectura de microservicios" → [0.21, -0.45, 0.87, 0.03, ...]
  (1536 dimensiones). Captura significado semántico, no solo palabras exactas
- Paso 5 — Vector Store: almacena vector + texto original + metadata
  Ejemplo de registro: { id, embedding[...], text: "...", metadata: { source, chunk_index } }

**Nota de diseño**: Pipeline horizontal con 5 bloques. El bloque activo en cian
brillante, los siguientes en azul apagado. Columna derecha: ejemplo de código/dato
para los pasos 4 y 5 (vector numérico truncado, registro JSON). Esta es la
diapositiva más densa — respetar el tiempo de 8 minutos.

**Discurso**:

"La ingesta ocurre una sola vez, o cada vez que actualizamos nuestros documentos.
No hay un LLM generativo en esta fase: el embedding model es un modelo encoder,
especializado en representar significado como números, no en generar texto.

El chunking es importante: si los chunks son muy grandes, metemos mucho ruido
en el contexto. Si son muy pequeños, perdemos coherencia. El overlap resuelve
el problema de frontera: si una idea importante cae justo entre dos fragmentos,
la van a ver en ambos.

El vector resultante no tiene sentido para un humano, pero para el modelo dos
vectores cercanos significan dos textos semánticamente similares, aunque usen
palabras completamente distintas."

---

## Diapositiva 6 — Fase de Consulta (pasos 6 a 8)

**Contenido**:
- Paso 6 — Query Encoder: la pregunta pasa por el MISMO modelo embedding que la ingesta
- Paso 7 — Retriever: similitud coseno busca vectores cercanos (mismo ángulo = mismo significado), devuelve top-k
- Paso 8 — Reranker (opcional): cross-encoder re-evalúa query+chunk en par, más preciso pero más costoso

**Nota de diseño**: Pipeline horizontal continuando desde diap 5. Resaltar en cian
los pasos 6–8. Columna derecha: visualización de similitud coseno (dos vectores,
ángulo entre ellos) y tabla de comparación Retriever (rápido, aproximado) vs.
Reranker (lento, preciso, costo).

**Discurso**:

"Aquí empieza el camino de la pregunta. Lo primero: el mismo modelo que usamos
para indexar, lo usamos para convertir la pregunta en vector. Esto es crítico —
si cambian el modelo de embeddings, tienen que reindexar todo.

El retriever hace una búsqueda vectorial: encuentra los fragmentos cuyo vector
está más cerca al de la pregunta. La similitud coseno mide el ángulo entre dos
vectores: si apuntan en la misma dirección, son semánticamente similares. El
top-k define cuántos fragmentos recuperamos — más fragmentos, más contexto, pero
también más tokens y más costo.

El reranker es el segundo filtro. El retriever es rápido pero aproximado —
compara vectores por separado. El reranker ve la pregunta y cada fragmento juntos,
como si los leyera en par, y decide cuál es más relevante realmente. Más preciso,
pero hasta aquí seguimos sin haber llamado al LLM generativo. Solo modelos de
encoding y scoring."

---

## Diapositiva 7 — Generación y Guardrails (pasos 9 a 11)

**Contenido**:
- Paso 9 — Prompt Builder: combina instrucciones + chunks rerankeados + pregunta del usuario
- Paso 10 — LLM: recién aquí entra el modelo generativo (Claude, GPT-4, Gemini) con contexto inyectado
- Paso 11 — Response + Citations: respuesta con referencias explícitas a las fuentes recuperadas
- Guardrails: Input (filtrar dañinas/PII) | Output (anti-alucinación) | Audit log | Access control

**Nota de diseño**: Pipeline completado con pasos 9–11 en cian. Debajo, una capa
visual de "envoltorio" en amarillo/naranja etiquetada "Guardrails" que rodea
todo el pipeline — no es un paso, es una membrana de protección. Frase ancla:
*"El LLM entra al final del pipeline, no al principio."*

**Discurso**:

"Recién en el paso 9 armamos el prompt. Y en el 10 llamamos al LLM. Todo lo
anterior fue preparación: indexación, búsqueda, filtrado. El LLM solo ve el
contexto que nosotros le pasamos más la pregunta. Si el pipeline está bien hecho,
el LLM no tiene razón para alucinar porque tiene la información frente a él.

Los guardrails no son un paso en el flujo: son una capa que envuelve todo. Sin
input guardrails, cualquiera puede preguntarle cosas que no debería. Sin output
guardrails, el LLM puede devolver respuestas que no están en los documentos y
que nadie puede verificar. En contexto empresarial, la trazabilidad y el control
de acceso no son opcionales."

---

## Diapositiva 8 — Demo en vivo: n8n

**Nota para el presentador**: Esta diapositiva es solo la portada de la demo.
La demo vive en n8n, no en la presentación. Tener el workflow de n8n abierto
y listo antes de la charla. Tener un escenario de respaldo (capturas del workflow)
en caso de problemas de red.

**Contenido**:
- n8n como herramienta: automatización de workflows de código abierto, visual
- Cada nodo del workflow = un componente de la arquitectura RAG
- Lo que vamos a ver en vivo:
  · Nodo de ingesta: leer archivos Markdown del Cerebro Digital
  · Nodo de chunking y embedding
  · Nodo de vector store (inserción)
  · Trigger de consulta: preguntar algo sobre los docs
  · Nodo de retrieval: qué chunks devuelve
  · Nodo de LLM: respuesta con contexto

**Nota de diseño**: Screenshot del workflow de n8n con los nodos etiquetados con
los números del pipeline (1–11). Flecha o recuadro indicando "Demo en vivo →".
Fondo oscuro consistente con el resto.

**Discurso**:

"Ahora vamos a ver el pipeline completo en movimiento. Usamos n8n porque tiene
una ventaja única para aprender: cada componente de la arquitectura es un nodo
visible en el canvas. Van a poder ver físicamente cómo los datos fluyen de un
paso al siguiente.

[Cambiar a n8n]

Este workflow tiene exactamente los componentes que describimos: [recorrer los
nodos brevemente]. Vamos a ejecutar una consulta real sobre documentos reales y
ver qué recupera el retriever antes de pasárselo al LLM."

---

## Diapositiva 9 — Cuándo usar RAG

**Contenido**:
- Usar RAG cuando: conocimiento interno y cambiante, docs extensos, trazabilidad requerida
- No usar RAG cuando: el LLM base ya sabe suficiente, el problema es generación creativa,
  los documentos son pocos y caben en el prompt
- RAG vs. Fine-tuning: RAG inyecta contexto en runtime. Fine-tuning cambia los pesos
  del modelo. Fine-tuning es caro, lento, y se desactualiza. RAG es dinámico
- RAG vs. Prompt largo: con RAG recuperas lo relevante. Con prompt largo metes todo.
  Costo y calidad son mejores con RAG cuando el corpus es grande
- Caso ideal RAG en TCS: preguntas sobre arquitectura, precedentes de código,
  documentación interna, políticas, guías técnicas

**Nota de diseño**: Tabla de 3 columnas (RAG / Fine-tuning / Prompt largo) con
checkmarks y cruces por fila de criterio. Simple, escaneable en 30 segundos.

**Discurso**:

"RAG no es la respuesta a todo. Si la pregunta es '¿cómo se hace un for loop en
Python?', el LLM ya lo sabe. RAG tiene sentido cuando el conocimiento es tuyo,
está cambiando y el modelo base no lo tiene.

Fine-tuning a veces suena más serio porque 'entrenas el modelo', pero en
la práctica para la mayoría de los casos de uso empresarial RAG es superior:
más barato, más actualizable, más trazable. El fine-tuning brilla cuando quieres
cambiar el estilo o el comportamiento del modelo, no cuando quieres que sepa de
tus documentos."

---

## Diapositiva 10 — Cierre y siguientes pasos

**Contenido**:
- RAG = la técnica que hace que el LLM conozca tu mundo
- Pipeline completo: Ingesta (1–5) → Consulta (6–8) → Generación (9–11) + Guardrails
- Tienes el Cerebro Digital: ya tienes los documentos. RAG es el motor de consulta
- Siguientes pasos concretos:
  · Explorar n8n con el workflow de la demo (disponible en el repo)
  · Identificar un caso de uso propio: qué docs de tu equipo responderían preguntas
  · Evaluar opciones: NotebookLM para empezar rápido, n8n/LangChain para producción

**Nota de diseño**: Frase ancla grande: *"Ya tienes el conocimiento. RAG es el motor."*
Debajo, 3 tarjetas de acción numeradas (1. Explorar, 2. Identificar, 3. Evaluar).
Color verde `4CAF50` para las tarjetas de acción — invita a actuar.

**Discurso**:

"Hoy vieron que RAG no es magia: es un pipeline de componentes bien definidos,
cada uno con una responsabilidad clara. Lo más importante: ya tienen la parte
difícil hecha. El Cerebro Digital que construimos en la charla anterior es
exactamente el tipo de base de conocimiento que RAG necesita.

El workflow de n8n que vieron hoy va a quedar disponible en el repositorio de la
trilogía. Úsenlo, rómpanlo, modifíquenlo. El siguiente paso real es encontrar
una pregunta que su equipo se repite mucho y que ningún LLM sabe responder
sin contexto. Ese es su primer caso de uso RAG."
