# Guía de mejoras — Presentación "Cerebros Digitales" (TCS–Bancolombia)

Este documento es la especificación para reconstruir `Presentacion-Cerebros-Digitales.pptx`
a partir del guion v2 (`guion.md`). El deck actual tiene un problema estructural, no
de contenido: cada diapositiva es título + una sola frase resumen, con más de la
mitad del lienzo vacío. El contenido del guion es rico (comparativas, cronología,
capas conceptuales, preguntas por equipo) y ninguna de esas estructuras se refleja
visualmente. Objetivo: que cada diapositiva tenga un elemento visual real, no un
párrafo centrado en un fondo oscuro.

## 0. Bug a corregir primero

En la diapositiva de "Instrucciones, memoria y cerebro" el texto trae markdown
literal sin renderizar: `**instrucciones globales de GitHub Copilot**` y
`` `docs/brain/` `` aparecen con asteriscos y backticks visibles en pantalla.
Deben convertirse en negrita real y en fuente monoespaciada real, no en texto con
símbolos.

## 1. Sistema de diseño (mantener consistente en las 10 diapositivas)

- **Fondo**: oscuro en todo el deck (no solo portada/cierre) — `0B0F1A` o similar
  al azul-negro del grafo original, para que la portada no desentone con el resto.
- **Paleta**: tomar los colores ya presentes en el grafo de fondo (rosa/rojo
  `E8447A`-ish para nodos centrales, verde `4CAF50`, cian `26C6DA`, naranja
  `FF9800`, morado `AB47BC`, amarillo `FDD835`) y usarlos como acentos por
  sección temática — no los 6 a la vez en una misma diapositiva. Un color
  domina por diapositiva, el resto son texto en gris claro (`C7CDD9`) sobre
  fondo oscuro.
- **Motivo visual repetido**: nodos/círculos pequeños como viñetas y como marco
  de iconos, haciendo eco del grafo — así la portada no es un elemento aislado
  sino que anticipa el lenguaje visual del resto del deck.
- **Tipografía**: título 36-40pt bold, texto de apoyo 15-16pt, fuentes de la
  lista segura (Calibri/Arial para cuerpo). Nada de líneas o barras de acento
  bajo los títulos — usar espacio en blanco o un color de fondo sutil.
- **Cada diapositiva necesita un elemento visual**, no solo texto: diagrama,
  línea de tiempo, tarjetas o comparativa en columnas, según el punto de abajo.

## 2. Tratamiento por diapositiva

| # | Diapositiva | Problema actual | Tratamiento propuesto |
|---|---|---|---|
| 1 | Portada | Está bien encaminada; falta overlay para separar el grafo del texto | Overlay negro 35-40% sobre la imagen del grafo para que el título resalte sin perder el patrón de fondo |
| 2 | El problema | Un párrafo, resto vacío | Frase corta como estadística/pregunta grande + un ícono simple (ej. burbujas de chat repitiéndose) |
| 3 | El concepto | La comparativa RAG / grafo / wiki está aplastada en una frase | **3 columnas** (tarjetas): RAG, Grafo semántico, Wiki enlazado — cada una con 1 línea de qué es + 1 línea de trade-off. Wiki enlazado marcado como la opción elegida (acento de color) |
| 4 | Cómo se construye | Párrafo plano | Diagrama de flujo simple: Repo → `docs/brain/` → archivo por concepto → hub → PR humano. 4-5 pasos con flechas |
| 5 | Instrucciones, memoria y cerebro | Bullets planos + bug de markdown | **Diagrama de 3 capas apiladas o 3 columnas**: Instrucciones / Memoria / Cerebro, cada una con su definición corta. Footer con la pieza clave en negrita real |
| 6 | La evidencia | Una frase de cronología | **Línea de tiempo horizontal** con 4-5 hitos (aprendizaje → piloto 29-jul → expansión → hub global → adopción ~2 semanas) |
| 7 | Aplicación al banco | Un párrafo genérico | **4 tarjetas** (QA / Pruebas / Infraestructura / Backend), cada una con su pregunta específica del guion v2 |
| 8 | Perfil personal vs. cerebro corporativo (NUEVA) | No existía como diapositiva propia | **Comparativa de 2 columnas**: Cerebro corporativo (compartido, con PR) vs. Perfil personal (privado, no compartido) |
| 9 | Restricciones del entorno | Párrafo plano | 2 tarjetas lado a lado: GitHub Copilot (✓ viable) vs. Microsoft 365 Copilot (✗ bloqueado), con el motivo de cada una |
| 10 | Cierre | Párrafo plano | Frase ancla grande ("El activo no es la herramienta; es el conocimiento") + 2-3 próximos pasos como lista corta con íconos |

## 3. Contenido fuente

Todo el texto de discurso, tiempos y contenido de cada diapositiva vive en
`guion.md` (v2, 10 diapositivas). Ese documento es la fuente de verdad — esta
guía solo define el tratamiento visual, no reescribe el contenido.

## 4. QA obligatorio antes de entregar

- Verificar que no quede ningún `**`, `` ` `` u otro símbolo markdown sin
  renderizar en el texto de las diapositivas.
- Revisar que ninguna diapositiva quede con más del 40% del lienzo vacío.
- Confirmar contraste de texto sobre fondo oscuro en todos los elementos,
  incluidas las tarjetas de color.
- Revisar que los números de página y el eyebrow ("CEREBROS DIGITALES ·
  TCS–BANCOLOMBIA") se mantengan consistentes en las 10 diapositivas.
