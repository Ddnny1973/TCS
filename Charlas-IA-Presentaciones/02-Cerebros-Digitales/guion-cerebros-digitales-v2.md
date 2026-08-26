# Guion de presentación — Cerebros Digitales (TCS–Bancolombia)

**Duración**: 45 minutos
**Formato**: conversación guiada con mucha participación y preguntas
**Enfoque**: productividad en los procesos del banco (QA, pruebas, infraestructura, backend, etc.)
**Estado**: v2 — pendientes resueltos, 10 diapositivas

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

**Contenido**: La memoria vive fuera de la IA. Karpathy / LLM Wiki. Comparativa de
las tres formas de dar memoria a una IA: RAG, grafo semántico, wiki enlazado.
Definición de Cerebro Digital.

**Discurso**:

"La idea no es nueva, pero tiene un nombre conocido: Karpathy lo llama LLM Wiki y
el mensaje central es 'la ventana de contexto es el cuello de botella; el sistema
de archivos es la respuesta'. La IA no es la memoria: la IA consulta una memoria
que existe fuera de ella, en archivos que tú controlas. Hay tres formas de darle
memoria a una IA: el RAG, que recupera al vuelo pero no construye conocimiento;
el grafo semántico, que es poderoso pero complejo; y el wiki enlazado, que es
simple, legible por humanos y perfecto para nuestro contexto."

---

## Diapositiva 4 — Cómo se construye

**Contenido**: GitHub + Markdown + Wiki. Hub (`_index`), archivos por concepto,
frontmatter, wikilinks. Human-in-the-loop: IA propone, humano valida, PR.

**Discurso**:

"La construcción es simple a propósito: un repositorio, una carpeta `docs/brain/`,
un archivo por concepto, y un hub que es la puerta de entrada. Los enlaces entre
archivos son el grafo que vieron de fondo. Y la regla de oro: la IA propone, el
humano valida. Nadie puede escribir en la memoria sin revisión."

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
y lo actualice en el mismo PR cuando el código contradiga lo documentado. Sin
instrucciones, el cerebro se queda viejo; sin cerebro, las instrucciones no
tienen de dónde sacar conocimiento. El mantenimiento lo hace la propia IA."

---

## Diapositiva 6 — La evidencia

**Contenido**: Línea de tiempo: 1 semana de aprendizaje → piloto (29-jul) →
expansión → hub global → adopción en ~2 semanas.

**Discurso**:

"Lo importante: esto no es teoría. Hace poco menos de un mes esto no existía. Con
una semana de estudio y práctica directa en un proyecto real, montamos el piloto.
Los resultados se vieron en días: se dejó de repetir contexto, las respuestas se
volvieron consistentes con el conocimiento acumulado, y los aprendizajes dejaron
de perderse. En dos semanas pasó de piloto a todos los repositorios y al cerebro
global. Déjenme mostrarles el grafo en vivo."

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

**Contenido**: El activo no es la herramienta; es el conocimiento. Próximos
pasos: piloto en un equipo, definir estructura, medir.

**Discurso**:

"La conclusión de la investigación: el activo principal no es GitHub Copilot ni
ninguna herramienta. El activo es el conocimiento almacenado. Las herramientas
cambian; la memoria permanece. Los siguientes pasos serían elegir un equipo para
el primer piloto y definir qué memoria le aporta más valor. Vamos con las
preguntas finales."

---

## Notas de evolución del guion

- [x] Ajustar tiempos si la participación se extiende → resuelto: diapositiva 7
      es el único punto de recorte flexible (ver tabla de esquema).
- [x] Decidir si el perfil personal merece diapositiva propia → resuelto: sí,
      ahora es la diapositiva 8, separada de la lluvia de ideas.
- [x] Evaluar añadir al script el modo de exportar la imagen del grafo →
      resuelto: se añadió `grafo-backup.png` como respaldo del live demo.
- [x] Afinar el bloque de aplicación por equipos con las ideas recogidas →
      resuelto: pregunta base + pregunta específica por cada una de las 4 áreas.
