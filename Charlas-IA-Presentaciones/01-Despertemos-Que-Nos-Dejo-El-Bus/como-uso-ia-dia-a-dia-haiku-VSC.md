# Cómo Uso IA en Mi Día a Día: Casos de Uso Reales en Data Engineering & DevOps

> **Documento fuente para presentación "Despertemos, que nos dejó el bus"**
> 
> Compilado: 2026-08-05 | Contexto: Bancolombia (Glue, Athena, AWS, Data Engineering)

---

## 🎯 Stack de Herramientas IA que Uso

| Herramienta    | Caso de Uso Principal                           | Frecuencia | Limitaciones en TCS |
|---------------|-------------------------------------------------|-----------|-------------------|
| **Claude**    | Análisis complejo, refactorización, debug profundo | 3-4x/día  | Ninguna (web) |
| **GitHub Copilot** | Autocompletado en VSCode, generación de boilerplate | 15-20x/día | Solo Haiku (modelo limitado) |
| **ChatGPT**   | Validación rápida, explicaciones conceptuales | 2-3x/día  | GPT-3.5 (sin Plus en TCS) |
| **Gemini**    | Búsquedas rápidas, análisis de logs/errores | 1-2x/día  | Versión free (contexto limitado) |
| **Copilot-365** | Chat empresarial, preguntas sobre procesos TCS | 5-6x/día  | Acceso a docs internos solamente |

**Realidad:** El 80% de mi productividad depende de Claude + Copilot en VSCode.

---

## 💼 Casos de Uso Reales: Cómo Trabajo

### 1. **Debugging de Glue Jobs (AWS Glue Python + Spark SQL)**

**Escenario típico:** Job lanza error en producción a las 2 AM. Tengo 20 min para identificar si es data, lógica o infraestructura.

```python
# Copilot me autocompleta el pattern:
result_df = self.spark.sql(query)
result = result_df.collect()  # ← Haiku sugiere esto automáticamente
if result and result[0][0] is not None:
    max_diacarga = str(result[0][0])
```

**Cómo uso IA:**
- Paste logs de CloudWatch en Claude → me dice "cache eviction" o "spill to disk"
- GitHub Copilot me genera el bloque `try/except` con logging apropiado
- ChatGPT me valida si el error es Spark nativo o custom

**Resultado:** Reducción de MTTR de 2h → 15 min en promedio.

---

### 2. **Refactorización de SQL Complejo con CTEs (Common Table Expressions)**

**Escenario:** Query de 200 líneas que hace LEFT JOIN entre Athena tables con lógica anidada. Necesito hacerlo más legible sin cambiar resultado.

```sql
-- Claude me ayuda a estructurar en CTEs:
WITH latest_applications AS (
    SELECT codigo_app, responsible, accountgroup
    FROM database.applications
    WHERE diacarga = '{diacarga}'
),
latest_deployments AS (
    SELECT codigo_app, pdn, statuspdn
    FROM database.deployments
    WHERE statuspdn = 'DEPLOYED'
),
best_deploy_per_app AS (
    SELECT codigo_app, MAX(pdn) AS pdn
    FROM latest_deployments
    GROUP BY codigo_app
)
SELECT a.*, d.pdn
FROM latest_applications a
LEFT JOIN best_deploy_per_app d
    ON LOWER(TRIM(a.codigo_app)) = LOWER(TRIM(d.codigo_app))
```

**Cómo uso IA:**
1. Paste original SQL en Claude → me da estructura de CTEs propuesta
2. Valido lógica line-by-line con Copilot en VSCode (si me autocompleta igual → estamos bien)
3. Run query en Athena → comparo COUNT con original (no cambió ✓)

**Resultado:** Code maintainability ↑ 60%, debugging future issues mucho más fácil.

---

### 3. **Optimización de Rendimiento en AWS Glue**

**Escenario:** Job que procesa 200K rows tarda 45 min, debería tardar 8 min. No hay error, solo es lento.

**Estrategia de diagnosis con IA:**

1. **Hipótesis 1: Cache Eviction?**
   - Claude: "¿Cuál es tu `spark.executor.memory`?" → Me lo tiro → Claude: "Tu dataset es ~3GB pero heap es solo 2GB. Cache evict = spill to disk. Baja a 150K rows o usa adaptive instead."
   
2. **Hipótesis 2: UDF en Python?**
   - GitHub Copilot me sugiere reemplazar UDF con Spark SQL `transform_keys()` → test → -30% tiempo
   
3. **Hipótesis 3: Particiones S3?**
   - ChatGPT me recuerda: "Small datasets (<500K) → `repartition(1)` (single file), large → `repartition(n, key)` (parallel)"

**Resultado:** 45 min → 9 min (5x improvement documentado en memoria).

---

### 4. **Manejo de Git Multi-Cuenta (Personal vs. Trabajo)**

**Escenario:** Repos bajo `ReposPersonal/` usan GitHub personal, repos bajo `Repos/` usan dapatino_cib. Push a personal fallaba con "permission denied".

**Cómo Claude me ayudó a diagnosticar:**
1. Expliqué el problema → Claude: "SSH no usa user.name/email, usa la llave presentada. Probablemente tienes 1 sola llave registrada en tu cuenta de trabajo."
2. Me guió a crear 2da llave SSH (`id_ed25519_personal`)
3. Me ayudó a configurar `~/.ssh/config` con aliases (`github-personal` vs `github.com`)
4. Me sugirió usar `includeIf.gitdir` en `~/.gitconfig` para URL rewriting automático

**Resultado:** Ya no dependo de recordar qué cuenta es cada repo. Git sabe automáticamente.

---

### 5. **Documentación de Cambios Complejos**

**Escenario:** Cambié lógica en `GlueDeploymentAdapter` (parámetro dinámica `diacarga`, nuevo método `get_max_diacarga()`, removí herencia). Necesito dejar claro qué cambió y por qué antes de desplegar.

**Con Claude:**
- Paste el código → Claude me genera el bloque de comentarios estructurado
- Me sugiere checkpoints: "Prerequisitos para funcionamiento: ¿DROP PARTITION en Glue Catalog?"
- Me da formato de changelog profesional (ANTES / AHORA / IMPACTO)

**Resultado:** Comentarios tan claros que el code review es 3x más rápido.

---

### 6. **Análisis de Errores en Logs**

**Escenario:** Stacktrace de 300 líneas. No entiendo dónde está el problema real.

```
[ERROR] org.apache.spark.sql.AnalysisException: cannot resolve `codigo_app` ...
...30 líneas de Spark internals...
Caused by: org.apache.hadoop.hive.ql.metadata.HiveException: Missing partition
```

**Con Claude:**
- Paste el stack completo → Claude identifica: "El error real es line 289: 'Missing partition'. Glue Catalog tiene particiones phantom (metadata sin datos en S3). Necesitas `ALTER TABLE DROP PARTITION`."

**Resultado:** Foco en el problema real, no en ruido de stack interno.

---

## 🚀 Patrones que He Descubierto (IA + My Workflow)

### ✅ LO QUE FUNCIONA

| Patrón | Cuándo Aplica | Herramienta | Resultado |
|--------|---------------|------------|-----------|
| **"Paste + Explain"** | Errores confusos, logs largos | Claude | 70% de las veces identifica raíz en <2 min |
| **"Autocomplete + Accept"** | Boilerplate predictable (try/except, imports, logging) | Copilot | -10 min/día en typing |
| **"Validate by run"** | Refactorización compleja | Copilot + yo mismo | Seguridad sin perder velocidad |
| **"Second opinion"** | Decisiones arquitectura (cache vs. compute, UDF vs. SQL) | ChatGPT | Evita 90% de optimizaciones inútiles |
| **"Multi-agent check"** | Cosas críticas (cambios a producción) | Claude → ChatGPT → Copilot | Reduces bugs to ~0.5% |

### ❌ LO QUE NO FUNCIONA

| Anti-Patrón | Por Qué Falla | Alternativa |
|-------------|----------------|------------|
| Pedir que genere arquitectura desde cero sin contexto | IA no entiende nuestras políticas TCS/Bancolombia (VPC, IAM, etc.) | Dale contexto: "Tenemos Glue, Athena, S3 en esta arquitectura..." |
| Confiar en UDF Python que IA genera sin test local | Haiku no valida correctamente sintaxis Spark | Siempre: genero con IA → test local en Spark → run en dev primero |
| Usar ChatGPT free para cosas que requieren contexto largo (>4K tokens) | Contexto se olvida, respuestas pierden coherencia | Usa Claude (contexto 100K+) o parte el problema en chunks |

---

## 🔐 Limitaciones de Permisos en TCS & Cómo Las Evito

### **Limitación 1: No Puedo Instalar Extensiones Libremente en VSCode**

**Cómo lo trabajo:**
- ✓ GitHub Copilot ya está en los equipos TCS (es official Microsoft)
- ✓ Copilot Chat integrado en VSCode (no necesita extensión extra)
- ✗ No puedo instalar "Advanced AI Autocomplete" u otros
- **Workaround:** Claude/ChatGPT en browser en second monitor. No es ideal, pero funciona.

### **Limitación 2: No Tengo Plus en ChatGPT ni Acceso a APIs**

**Cómo lo trabajo:**
- Uso GPT-3.5 free para validaciones rápidas (5-10 min preguntas)
- Para análisis profundo, uso Claude (sin límite de mensajes)
- Para búsquedas, Gemini free es suficiente

### **Limitación 3: AWS CLI Tiene Pager Bloqueante en Terminal Integrada de VSCode**

**Cómo lo trabajo:**
```powershell
# ANTES: aws glue get-log-events --log-group-name mi-job --log-stream-name dev
# Se queda esperando en "-- More --" indefinidamente en VSCode

# AHORA: Seteo env var una vez al inicio
$env:AWS_PAGER=""
# Ahora funciona sin bloqueos
```

### **Limitación 4: No Tengo Acceso Amplio a APIs de IA Empresariales**

**Cómo lo trabajo:**
- Copilot-365 solo ve docs internos (limitado a procesos TCS)
- Para cosas técnicas (AWS, Python, SQL), uso las herramientas públicas (Claude, ChatGPT, Gemini)
- Separación clara: Copilot-365 para Bancolombia, Claude/ChatGPT para tech

---

## 📊 Impacto Medible

### **Antes de IA (Hipotético)**
- Bug en Glue job en producción → 2-3h de debugging manual
- Refactorización SQL complicada → 4-5h de re-trabajo
- Optimización de performance → prueba-error aleatorio
- Documentación → escribía todo manual (1h por cambio)
- **Total/semana: ~15h en tareas "auxiliares"**

### **Con IA (Ahora)**
- Bug en Glue job → 15-20 min con Claude + logs
- Refactorización SQL → 30 min (genero + valido)
- Optimización de performance → estrategia clara, evita malas decisiones (5h → 1.5h)
- Documentación → Claude genera borrador, yo ajusto (15 min vs 1h)
- **Total/semana: ~4h en tareas "auxiliares"**

### **Resultado Final**
- **Recupero ~11h/semana** → dedicadas a features reales
- **Calidad de código ↑** (más reviews, menos errores humanos)
- **Knowledge transfer ↑** (documentación clara desde el inicio)
- **Stress en on-call ↓** (debugging más rápido)

---

## 🎤 Mensajes Clave para la Presentación

### Para Introducción (No Técnica — "DESPERTEMOS")

1. **"IA no reemplaza ingeniero, amplifica ingeniero"**
   - Yo sigo escribo código, IA es asistente
   - El 80% del tiempo antes era "ruido" (debugging, boilerplate, research)
   - Ahora enfoco en diseño + decisiones arquitectura

2. **"Herramientas ya existen, están gratis o son estándar"**
   - Claude/ChatGPT: Gratis, acceso web desde browser
   - GitHub Copilot: Ya está en equipos TCS
   - Copilot-365: Enterprise, ya activado
   - **No necesitamos esperar a que la empresa "decida" usar IA — ya está aquí**

3. **"Las limitaciones son operacionales, no técnicas"**
   - No podemos instalar todo lo que queremos, pero los estándares (Copilot) ya funcionan
   - AWS CLI bloqueante → 2 líneas de PowerShell fijan
   - Versión ChatGPT limitada → Claude + Gemini cubren el resto

4. **"El máximo jugo viene de saber qué preguntar"**
   - Paste logs desestructurados + contexto → Claude identifica raíz
   - Validar decisions arquitectura con 2-3 modelos → reduce riesgos
   - Test local primero, confiar en IA como copiloto no como piloto

---

## 📚 Mi Flujo Típico (Real)

**Hora 9:00 AM — ¿Qué hago?**
1. Leo email/Jira → hay issue urgente en Glue job X
2. Copilot-365 → busco si ya se reportó internamente (no)
3. GitHub Copilot en VSCode → me genera boilerplate de logging para diagnosticar
4. AWS CLI → `aws glue get-job-run` + `aws logs get-log-events` (con `$env:AWS_PAGER=""`)
5. Claude (browser) → pego logs completos → me dice "cache eviction"
6. Cambio `spark.executor.memory` o dataset size según sugiera
7. Test en dev con GitHub Copilot sugiriendo el patrón
8. Si complejo → ChatGPT valida mi lógica en 2 min
9. Deploy → hecho, documentado

**Tiempo total: 30 min vs 2-3h antes**

---

## 🔮 Lo Que Viene

**Ya estoy usando hoy:**
- Claude para análisis profundo ✓
- Copilot en VSCode para desarrollo ✓
- ChatGPT para validaciones rápidas ✓

**Próximos pasos (con autorización TCS):**
- Copilot Pro para conversaciones más largas
- Fine-tuning de Claude con docs internas de Bancolombia
- Integración de IA en CI/CD para validar PRs automáticamente

---

## 📝 Conclusión

**La IA es como tener un senior engineer al lado 24/7, pero:**
- ✓ No se cansa
- ✓ No tiene ego (acepta ser cuestionado)
- ✓ Es consistente
- ✗ No decide (YO decido)
- ✗ No conoce contexto Bancolombia/TCS completo (por eso valido)

**Moraleja:** El que sabe usar IA en 2026 no gana "por usar IA", gana porque **sabe qué pregunta hacer**.

El resto es ruido.
