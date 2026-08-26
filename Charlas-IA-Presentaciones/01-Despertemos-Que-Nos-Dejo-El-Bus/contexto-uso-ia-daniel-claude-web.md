# Contexto: Cómo uso la IA en mi día a día
> Documento fuente para la presentación "Introducción a la IA / Cerebro Digital / RAG". Recopilado a partir de lo que tengo registrado sobre mi forma de trabajar. Úsalo como insumo y complétalo con lo que los otros agentes (Claude, Gemini, ChatGPT, Copilot 365) te devuelvan sobre el mismo prompt.

---

## 1. Quién soy / rol

- Cloud/data engineer y arquitecto en Bancolombia, dentro del **Centro de Excelencia (CdeE) de Arquitectura TI**.
- Mi equipo trabaja sobre **CloudCenter**, el data lake corporativo de Bancolombia en AWS, y sobre iniciativas relacionadas de IA y sostenibilidad.
- En paralelo tengo **consultoría freelance** (gestorconsultoria.com.co), donde gestiono infraestructura para pymes y firmas de abogados.
- Trabajo en un entorno Windows/PowerShell con VSCode.

---

## 2. Herramientas de IA que uso

| Herramienta | Uso principal |
|---|---|
| **Claude** | Trabajo técnico profundo, arquitectura, automatizaciones, documentación, este mismo tipo de reflexión/consolidación |
| **Gemini** | Casos de extracción de documentos (ej. Gemini 2.5 Flash para extracción de PDFs legales en n8n) |
| **ChatGPT** | (a completar con casos concretos) |
| **Copilot 365** | Casos de productividad ofimática / gobierno de IA interno |
| **GitHub Copilot (VSC)** | Desarrollo de código, principalmente con modelo **Haiku** |

**Nota:** este es el punto de partida — la idea es que cada agente (Claude, Gemini, ChatGPT, Copilot 365) reciba el mismo contexto y devuelva su propia lectura de "cómo trabajo", para triangular y enriquecer este documento.

---

## 3. Casos de uso reales por categoría

### 3.1 Arquitectura y desarrollo cloud (Bancolombia / CdeE)
- **CloudCenter (data lake AWS):** debugging de un Lambda de orquestación de Glue crawler (excepción `EntityNotFoundException` no manejada), tareas de Athena/Lake Formation (DDL, particiones, permisos LF-Tags).
- **NubEco (agente conversacional CloudCenter sobre Bedrock):** arquitectura de Lambdas MCP enrutando a herramientas especializadas (`calculateCO2`, `queryAgent`, `searchApplicationCode`), pipelines de despliegue IaC con CloudFormation, manejo de versionamiento/alias de Bedrock Agent.
- **ArcKit (pipeline de adherencia arquitectónica):** análisis de selección de modelo Bedrock evaluando ~49 model IDs, comparando Haiku 4.5 vs. Sonnet 4.5 como los finalistas.
- **Copilot Studio:** construcción de un agente para la base de conocimiento de gobierno de IA / UDZ de Bancolombia.
- Exploración de dinámicas de precio de Claude Sonnet 5 vs. 4.6 en el contexto de GitHub Copilot/VS Code.

### 3.2 Automatización (n8n) — profesional y consultoría
- Troubleshooting de workflows n8n conectando a DeepSeek vía la API de NVIDIA.
- Workflows n8n para extracción de PDFs legales usando Gemini 2.5 Flash.
- **Agenda Manuela:** workflow self-hosted que combina WhatsApp/Telegram + Google Calendar + Agente de IA + memoria de chat en Postgres (agendamiento automatizado).
- **Cliente Naranja Jurídica (firma de abogados):** workflow n8n de conciliación bancaria con detección de duplicados por distancia de Levenshtein + macro en Google Apps Script.
- **Cliente Mesa Barreneche y Cía:** procesamiento de pólizas de seguros en PDF vía n8n.
- Migración/recuperación de una carpeta de Google Drive (6.000 subcarpetas) usando la API v3 de Drive vía n8n — caso de troubleshooting complejo con automatización + IA para diagnóstico.

### 3.3 Gestión de conocimiento personal
- Estoy construyendo un **"cerebro digital"**: base de conocimiento personal estilo Obsidian, en Markdown, en repos locales.
- Hoy ese cerebro lo actualiza/consulta **GitHub Copilot desde VSCode** (le pido constantemente que lo mantenga al día).
- Objetivo: montar un **servidor MCP local** (stdio) para que **Claude** también tenga acceso de lectura a ese mismo cerebro y así compartir contexto entre ambas herramientas — sin duplicar el mantenimiento manual.
- Esto es, en esencia, un caso de uso real de **RAG casero / contextual** que conecta directamente con la charla 2 (Cerebro Digital) y la charla 3 (RAG).

### 3.4 Infraestructura y self-hosting
- Administro infraestructura self-hosted (n8n, Metabase, Odoo) en Hetzner y AWS.
- Despliegue de Metabase como BI-as-a-service para clientes de administración de condominios.
- Despliegues Odoo 18 en Docker multi-tenant.
- Configuración de reverse proxy nginx para subdominios propios.

---

## 4. Ángulos que le sirven a la charla "Despertemos que nos dejó el bus"

Ideas que emergen de lo anterior y que conectan directo con el tono motivador que buscas:

1. **No es una sola IA, es un ecosistema.** Uso 4-5 herramientas distintas según el trabajo: cada una tiene su fortaleza (Gemini para extracción documental, Copilot/Haiku para código rápido, Claude para razonamiento/arquitectura).
2. **La IA no reemplaza el criterio, lo apalanca.** Ejemplo perfecto: el caso de migración de Google Drive — la IA ayuda a diagnosticar y generar el plan de recuperación, pero el criterio técnico para auditar y decidir sigue siendo tuyo.
3. **Construir tu propio "segundo cerebro" es posible sin infraestructura enterprise.** El cerebro digital es un ejemplo tangible de cómo un ingeniero puede montar su propio sistema de contexto persistente con herramientas simples (Markdown + MCP local).
4. **La automatización con IA no es solo para "lo grande".** Los casos de consultoría (conciliación bancaria, pólizas, agendamiento) muestran que el mismo enfoque aplica a problemas pequeños y cotidianos, no solo a proyectos corporativos.
5. **Elegir el modelo correcto es parte del trabajo.** El análisis de ArcKit (49 modelos evaluados, Haiku vs Sonnet) es un buen ejemplo de que "usar IA bien" incluye decidir *cuál* IA usar para cada tarea, no solo usarla.

---

## 5. Vacíos por completar (con lo que sé, no puedo llenarlos)

Para la charla 1 en particular, esto lo tienes que aportar tú o recopilarlo de los otros agentes:

- [ ] Casos de uso concretos con **ChatGPT** (no tengo registro específico).
- [ ] Casos de uso concretos con **Copilot 365** más allá del agente de gobierno de IA.
- [ ] **Limitaciones de permisos en los equipos TCS**: qué está bloqueado exactamente (¿instalación de extensiones?, ¿acceso a internet/APIs externas?, ¿políticas de DLP?, ¿modelos permitidos?).
- [ ] Cómo le "sacas el jugo" concretamente a pesar de esas limitaciones (trucos, workarounds, flujos alternos).
- [ ] Métricas o anécdotas de impacto (tiempo ahorrado, errores evitados) que sirvan como gancho motivador para la charla 1.

---

*Generado como insumo de trabajo — combínalo con las respuestas que obtengas de Claude, Gemini, ChatGPT y Copilot 365 al mismo prompt.*
