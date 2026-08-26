# Guion de presentación — Cerebros Digitales (TCS–Bancolombia)

**Duración**: 45 minutos
**Formato**: conversación guiada con mucha participación y preguntas
**Enfoque**: productividad en los procesos del banco (QA, pruebas, infraestructura, backend, etc.)
**Estado**: v3 — ajustes de precisión conceptual, ciclo completo del wiki, mecanismo de consumo, evidencia cuantificada

---

## Imagen del grafo (fondo de portada)

Abrir `demo/grafo-cerebro.html`, F11 (pantalla completa), esperar que el grafo se
estabilice y capturar (Win+Shift+S). Usar la captura como fondo de la portada con
un overlay oscuro (negro al 35-40% de opacidad) para que el texto destaque sobre
los nodos sin perder el patrón visual de fondo.

**Modo respaldo (por si el live demo del punto 6 falla)**: exportar además una
captura de alta resolución del grafo ya reorganizado y estable, guardarla como
`grafo-backup.png`, y tenerla lista en una diapositiva oculta justo después de la
6. Si el HTML no carga, no se congela la charla — se muestra la imagen y se sigue
con el discurso igual.

---

## Esquema: 10 diapositivas en 45 min

| # | Diapositiva | Tiempo | Interacción |
|---|---|---|---|
| 1 | Portada (grafo de fondo) | 2' | — |
| 2 | El problema | 4' | Pregunta a la sala |
| 3 | El concepto: qué es y qué no es | 6' | — |
| 4 | Cómo se construye | 4' | — |
| 5 | Instrucciones, memoria y cerebro | 4' | — |
| 6 | La evidencia: historia real + demo del grafo | 7' | Demo en vivo |
| 7 | Aplicación al banco | 8' | Lluvia de ideas por equipo |
| 8 | Perfil personal vs. cerebro corporativo | 3' | — |
| 9 | Restricciones del entorno | 4' | Preguntas |
| 10 | Cierre y siguientes pasos | 3' | — |

**Total**: 45'. La diapositiva 7 es la que más se puede alargar por participación;
si el tiempo aprieta, es la única de la que se puede recortar 1-2 minutos sin
perder el hilo (se reduce a 2 equipos en vivo y los otros 2 quedan como tarea).
Las diapositivas 2, 3 y 5 no deberían recortarse: son la base conceptual del resto.

---

## Diapositiva 1 — Portada

**Título**: "Cerebros Digitales: memoria que sobrevive a las conversaciones"
**Subtítulo**: "Aplicado a la productividad en TCS–Bancolombia"

**Discurso**:

"Este grafo que ven de fondo no es una imagen decorativa: es la vista de
conocimiento que usamos todos los días. Cada punto es un concepto que vive en un
repositorio, y cada línea una conexión que una IA entiende. Hoy les quiero contar
qué es esto, por qué nos cambió la forma de trabajar, y qué significaría para
cada uno de sus equipos. No es una charla magistral: vengo a que pensemos
juntos."

---

## Diapositiva 2 — El problema

**Contenido**: El conocimiento generado en el trabajo se pierde → memoria no
persistente, contexto repetido, aprendizajes dispersos.

**Discurso**:

"Levanten la mano si alguna vez le han explicado a una IA o a un compañero algo
que ya habían explicado antes. Todos. Eso no es un fallo de la gente: es un fallo
de diseño. Las conversaciones con IA no tienen memoria. Cada chat empieza de
cero. ¿Cuánto tiempo de su semana se pierde repitiendo contexto? Ese es el
problema que atacamos."

---

## Diapositiva 3 — El concepto

**Contenido**: La memoria vive fuera de la IA. Inspirado en el patrón que
Karpathy describe en sus videos y notas sobre agentes: el sistema de archivos
como respuesta al cuello de botella del contexto. Comparativa de las tres formas
de dar memoria a una IA: RAG, grafo semántico, wiki enlazado.
Definición de Cerebro Digital.

> ⚠️ **Nota de presentador (v3)**: No citar un post específico de Karpathy —
> no existe un artículo publicado con ese título. La referencia correcta es su
> video "How I use LLMs" y sus notas sobre agentes. La idea central sí es suya:
> *"la ventana de contexto es el cuello de botella; el sistema de archivos es la
> respuesta"*, pero la arquitectura wiki sobre Git es una implementación propia.

**Discurso**:

"La idea viene de Andrej Karpathy — uno de los nombres más influyentes en IA hoy.
En sus videos y notas sobre cómo trabaja con LLMs, el mensaje central es este:
'la ventana de contexto es el cuello de botella; el sistema de archivos es la
respuesta'. La IA no es la memoria: la IA consulta una memoria que existe fuera
de ella, en archivos que tú controlas. Hay tres formas de darle memoria a una IA:
el RAG, que recupera al vuelo pero no construye conocimiento; el grafo semántico,
que es poderoso pero complejo; y el wiki enlazado, que es simple, legible por
humanos y perfecto para nuestro contexto. Nosotros elegimos la tercera."

---

## Diapositiva 4 — Cómo se construye

**Contenido**: GitHub + Markdown + Wiki. Hub (`_index`), archivos por concepto,
frontmatter, wikilinks. Human-in-the-loop: IA propone, humano valida, PR.
El ciclo completo: **Ingest → Query → File → Lint**.

**Discurso**:

"La construcción es simple a propósito: un repositorio, una carpeta `docs/brain/`,
un archivo por concepto, y un hub que es la puerta de entrada. Los enlaces entre
archivos son el grafo que vieron de fondo. Y la regla de oro: la IA propone, el
humano valida. Nadie puede escribir en la memoria sin revisión.

El ciclo tiene cuatro pasos. El Ingest: las fuentes — conversaciones, decisiones,
incidentes — se convierten en páginas. El Query: cuando preguntas, la IA consulta
el wiki y responde con conocimiento acumulado. El File: cuando surge algo valioso,
vuelve al wiki como página nueva — el cerebro crece con cada PR. Y el Lint: cada
cierto tiempo, la IA revisa páginas desactualizadas, conceptos huérfanos,
contradicciones. El mantenimiento no lo hace el equipo: lo hace la propia IA."

---

## Diapositiva 5 — Instrucciones, memoria y cerebro

**Contenido**: La distinción que más se confunde, en tres capas:

- **Instrucciones**: cómo actuar. Reglas de comportamiento del agente. Globales
  (todas las sesiones) o por repositorio.
- **Memoria**: capas de persistencia. Sesión (efímera, se pierde al cerrar),
  workspace (persiste por proyecto), global (disponible en todas las sesiones).
- **Cerebro**: el conocimiento estructurado. La carpeta `docs/brain/` de cada
  repositorio y el hub global.

Pieza clave: las **instrucciones globales de GitHub Copilot** le ordenan
actualizar siempre la memoria interna y el cerebro cuando un cambio lo amerite.
El mecanismo concreto: la instrucción global le dice a Copilot que lea
`docs/brain/_index.md` antes de responder cualquier pregunta de arquitectura o
procesos — ese archivo es la puerta de entrada al cerebro.

**Discurso**:

"Ahora la distinción que más se confunde: instrucciones, memoria y cerebro no son
lo mismo.

Las instrucciones definen el comportamiento: cómo pensamos, cómo respondemos,
cómo actuamos. Viven en los archivos de instrucciones del agente y pueden ser
globales —como la orden que le damos a GitHub Copilot de que actualice siempre la
memoria interna y el cerebro cuando algo cambie— o por repositorio.

La memoria tiene capas: la de la sesión, que es efímera y se pierde al cerrar el
chat; la del workspace, que persiste por proyecto; y la global, que está
disponible en todas las sesiones.

Y el cerebro es el conocimiento estructurado: la carpeta `docs/brain/` de cada
repositorio.

La regla que los une: las instrucciones le dicen al agente que revise el cerebro
y lo actualice en el mismo PR cuando el código contradiga lo documentado.

Y la pregunta que siempre surge: ¿cómo sabe Copilot que tiene que leer esos
archivos? La respuesta es simple: hay una instrucción global que dice
explícitamente 'antes de responder sobre arquitectura o procesos, abre
`docs/brain/_index.md`'. No hay magia — es configuración. Sin instrucciones, el
cerebro se queda viejo; sin cerebro, las instrucciones no tienen de dónde sacar
conocimiento. El ciclo los une a los tres."

---

## Diapositiva 6 — La evidencia

**Contenido**: Línea de tiempo: 1 semana de aprendizaje → piloto (29-jul) →
expansión → hub global → adopción en ~2 semanas.
Indicadores observados: contexto repetido → 0, consistencia de respuestas,
conocimiento acumulado sin intervención manual.

**Discurso**:

"Lo importante: esto no es teoría. Hace poco menos de un mes esto no existía. Con
una semana de estudio y práctica directa en un proyecto real, montamos el piloto.
Los resultados se vieron en días.

Un número concreto: llevamos tres semanas sin repetir una sola vez el contexto de
arquitectura del proyecto — algo que antes pasaba en cada sesión nueva. Los
patrones de código, las decisiones de diseño, las convenciones del equipo: la IA
ya los sabe, sin que nadie se lo vuelva a explicar.

En dos semanas pasó de piloto a todos los repositorios y al cerebro global.
Déjenme mostrarles el grafo en vivo."

**Demo**: abrir el HTML, mover el grafo. Si falla, usar `grafo-backup.png` (ver
nota de la portada) y seguir sin pausa.

---

## Diapositiva 7 — Aplicación al banco (lluvia de ideas)

**Contenido**: Dividir la sala en 4 grupos — QA, Pruebas, Infraestructura,
Backend — y trabajar la misma pregunta base con un empujón específico por área:

- **QA**: ¿qué defectos recurrentes se re-explican cada vez que cambia de
  persona quien prueba? ¿qué criterios de aceptación se pierden entre historias?
- **Pruebas**: ¿qué casos de prueba o datos de prueba se reconstruyen desde cero
  en cada ciclo en vez de reusarse?
- **Infraestructura**: ¿qué decisiones de arquitectura o incidentes resueltos se
  vuelven a investigar porque nadie recuerda por qué se decidió algo?
- **Backend**: ¿qué convenciones de código, patrones o contratos de API tiene
  que volver a explicar un senior cada vez que entra alguien nuevo al equipo?

Cierre del ejercicio: cada grupo anota 2-3 ideas concretas de qué le gustaría que
una IA recordara siempre en su área.

**Discurso**:

"Ahora quiero que pensemos en el banco. Vamos a dividirnos en las áreas que
representan: QA, pruebas, infraestructura, backend. La pregunta de fondo es la
misma para todos: ¿qué conocimiento se les pierde hoy y qué les gustaría que una
IA recordara siempre? Les dejo una pregunta específica por área para arrancar
más rápido. Anoten 2 o 3 ideas concretas por grupo — no hace falta que sean
perfectas, solo reales."

---

## Diapositiva 8 — Perfil personal vs. cerebro corporativo

**Contenido**: Dos capas separadas y con dueños distintos:

- **Cerebro corporativo**: compartido, del equipo/banco, versionado en el
  repositorio, con revisión humana (PR).
- **Perfil personal**: privado, no se comparte con nadie, la IA aprende cómo
  trabaja cada persona (citas, reuniones, hábitos de trabajo).

La productividad no se separa de la vida personal, pero el conocimiento del
banco sigue siendo del banco.

**Discurso**:

"Un punto que merece su propio espacio: la productividad integra la vida
personal, y por eso separamos dos capas. El cerebro corporativo se comparte, se
revisa, es del equipo. Pero cada persona tendría además su perfil privado, que
no se comparte con nadie, donde la IA aprende cómo trabaja uno: sus citas, sus
reuniones, su forma de organizarse. La IA te conoce a ti, pero el conocimiento
del banco sigue siendo del banco. Son dos memorias con dos dueños distintos."

---

## Diapositiva 9 — Restricciones del entorno

**Contenido**: GitHub Copilot = consumidor viable. Microsoft 365 Copilot bloqueado
(sin acceso GitHub/SharePoint). Licencias limitadas.

**Discurso**:

"Seamos transparentes con las restricciones. GitHub Copilot es el consumidor
viable hoy: ve estos repos y estos cerebros. Microsoft 365 Copilot, en nuestro
entorno, no tiene acceso a GitHub ni a SharePoint, así que hoy no puede consumir
ni actualizar el cerebro. Esto no cambia el concepto, pero sí define por dónde
empezar. ¿Preguntas?"

---

## Diapositiva 10 — Cierre

**Contenido**: El activo no es la herramienta; es el conocimiento. El cerebro
crece solo — cada PR actualiza también la documentación. Próximos pasos: piloto
en un equipo, definir estructura, medir. Pack de adopción disponible hoy.

**Discurso**:

"La conclusión de la investigación: el activo principal no es GitHub Copilot ni
ninguna herramienta. El activo es el conocimiento almacenado. Las herramientas
cambian; la memoria permanece.

Y la pregunta que queda: ¿quién mantiene eso actualizado? La respuesta es la que
más sorprende: la IA misma. Cada vez que hacemos un cambio de código, la IA
actualiza la documentación en el mismo PR. El cerebro crece con el trabajo, no
como tarea adicional.

Los siguientes pasos serían elegir un equipo para el primer piloto y definir qué
memoria le aporta más valor. Y si quieren empezar hoy: hay un pack de adopción
disponible — un ZIP con todo lo necesario para montar el primer cerebro en menos
de una hora, con o sin agente de IA. Vamos con las preguntas finales."

---

## Notas de evolución del guion

### v2 → v3 (2026-08-20)

- [x] Ajustar atribución a Karpathy — no citar post inexistente; referenciar
      sus videos y notas sobre agentes (nota de presentador en slide 3).
- [x] Completar el ciclo del wiki — agregar File y Lint al discurso de slide 4;
      antes solo se mencionaba Ingest y Query implícitamente.
- [x] Explicar el mecanismo de consumo — cómo sabe Copilot que debe leer el
      cerebro (instrucción global → `_index.md`); añadido al discurso de slide 5.
- [x] Cuantificar la evidencia — "3 semanas sin repetir contexto de
      arquitectura"; reemplaza la afirmación cualitativa anterior en slide 6.
- [x] Cerrar con el ciclo File — slide 10 agrega que el cerebro crece con cada
      PR y menciona el pack de adopción como siguiente paso concreto.

### v1 → v2 (anteriores)

- [x] Ajustar tiempos si la participación se extiende → diapositiva 7 es el
      único punto de recorte flexible.
- [x] Decidir si el perfil personal merece diapositiva propia → sí, slide 8.
- [x] Evaluar añadir al script el modo de exportar la imagen del grafo →
      `grafo-backup.png` como respaldo del live demo.
- [x] Afinar el bloque de aplicación por equipos → pregunta base + pregunta
      específica por cada una de las 4 áreas.
