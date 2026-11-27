# Informe final del proyecto integrador

- **Proyecto:** Pruebas asistidas por IA para el módulo de pedidos
- **Estudiante:** David Felipe Deulufeutt Cortinez
- **Repositorio:** https://github.com/Neteru-Star/asistente-pruebas-pedido
- **Fecha:** 2026-11-27

## 1. Resumen

Un equipo de cinco estudiantes desarrolla una aplicación de inventario y pedidos para una papelería, sin pruebas
automáticas. Los errores del módulo de pedidos aparecieron en las demostraciones: el inventario quedó en −40
cuadernos, los descuentos se combinaban mal y salían totales como $11.899,9999. La solución es una herramienta de
línea de comandos en Python que usa IA para proponer pruebas del módulo de pedidos. La herramienta nunca envía
el `.env` ni la base de datos real a la IA, y deja que una persona acepte, edite o descarte cada prueba. Usé IA en
las seis fases: prompts, requisitos, diseño, código, revisión de seguridad, pruebas y pipeline. El resultado
principal de la verificación: 87 pruebas con 100 % de cobertura del paquete `asistente`, y 14 errores
introducidos a propósito que las pruebas detectan. En el camino encontré errores reales de la IA en requisitos,
diseño, código y pruebas (sección 4).

## 2. Problema y usuario

**Quién tiene el problema:** el líder de un equipo estudiantil de 5 personas, de las cuales 4 programan, que
desarrolla la aplicación de inventario y pedidos de una papelería en Python, Flask y SQLite. El cliente lo simuló
un compañero en una entrevista por chat. Antes de empezar autorizó usar la conversación con IA, con la condición
de que no apareciera su nombre.

**Cómo lo resolvía antes:** no tenía pruebas automáticas. Los errores se descubrían en las demostraciones; el
más grave fue que el sistema dejó vender 120 cuadernos con 80 en stock.

**Qué necesita:** pruebas del módulo de pedidos que alguien del equipo revise una por una (N-07), sin enviar
claves ni datos de clientes a una IA externa (N-12: «Eso no se puede mandar a ninguna IA externa») y sin costo
(N-16).

Evidencias: la propuesta del módulo 1 está en
[docs/modulo1_banco_de_prompts_y_propuesta.docx](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo1_banco_de_prompts_y_propuesta.docx)
(parte B). La entrevista, las 18 necesidades, las 10 historias y los 7 RNF están en
[docs/modulo2_requisitos_y_bitacora.docx](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo2_requisitos_y_bitacora.docx).

## 3. La IA en el ciclo de vida

| Módulo y fase | Qué hice con IA | Herramienta | Evidencia | Cómo verifiqué |
|---|---|---|---|---|
| 1. Fundamentos | Evalué un banco de 10 prompts (rol, contexto, tarea, formato y restricciones) y redacté la propuesta del proyecto | Claude Opus 5.5 en claude.ai | [Banco y propuesta](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo1_banco_de_prompts_y_propuesta.docx) | Ejecuté el código de cada respuesta: el prompt 1 original usaba `float` para dinero y no validaba el cupón (calidad 3); con restricciones nuevas pasó a 5 y lo comprobé con pruebas |
| 2. Requisitos | Guion de la entrevista, extracción de necesidades con cita, historias con Gherkin, RNF y revisión de defectos | Claude Opus 5.5, aplicación de escritorio | [Requisitos y bitácora](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo2_requisitos_y_bitacora.docx) | Busqué las 18 citas palabra por palabra en la transcripción y recalculé los ejemplos ($51.300, $1.178) |
| 3. Diseño | Matriz de alternativas, diagramas C4 en Mermaid, ADR-001, modelo de datos y comandos | Claude Code (Claude Opus 5.5) | [Diseño y ADR](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo3_diseno_y_adr.docx) | Matriz recalculada con un script (A 105, B 74, C 70) y probada con las 15 625 combinaciones de pesos; diagramas renderizados; todo comparado con mis requisitos de la semana 3, que le pasé al asistente |
| 4. Código | Contrato y pruebas primero de HU-10, implementación, refactor, y revisión de seguridad con un agente revisor independiente | Claude Code en modo agente, rama propia | [archivos.py](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/asistente/archivos.py), [revision_seguridad.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/revision_seguridad.md), [bitácora, entradas 1 a 10](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/bitacora_ia.md) | Commits en rojo, verde y refactor ([e1b6ba6](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/e1b6ba6), [92a51d2](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/92a51d2), [c97bf66](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/c97bf66)); ruff, pip-audit y cada hallazgo de la IA reproducido en Python antes de corregirlo |
| 5. Pruebas | Pruebas escritas por un agente a partir de la regla y de la tabla de casos, sin ver el código; datos sintéticos | Claude Code con un subagente | [registro_pruebas.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/registro_pruebas.md), [tests/](https://github.com/Neteru-Star/asistente-pruebas-pedido/tree/main/tests), [bitácora, entradas 11 a 13](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/bitacora_ia.md) | Las tres preguntas a cada prueba y 14 errores introducidos a propósito ([sección 3 del registro](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/registro_pruebas.md#3-romper-el-código-a-propósito)) |
| 6. Operación | Pipeline de integración continua que corre ruff, pytest con cobertura mínima de 70 % y pip-audit en Windows, macOS y Linux | Claude Code (Claude Opus 5.5) | [pruebas.yml](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/.github/workflows/pruebas.yml), [ejecuciones del pipeline](https://github.com/Neteru-Star/asistente-pruebas-pedido/actions) | La [ejecución 46031011373](https://github.com/Neteru-Star/asistente-pruebas-pedido/actions/runs/46031011373) quedó en verde en Linux (18 s), macOS (20 s) y Windows (27 s), dentro de los 5 minutos de RNF-02. El docente no pidió despliegue, así que no hay guía de despliegue ni plan de operación |

## 4. Verificación: lo que la IA hizo mal y cómo lo encontraste

En los casos 1 y 2 la comparación salió de mis propios documentos. En los casos 3 a 5 el asistente principal
(Claude Code) ejecutó las comprobaciones mientras verificaba el trabajo de otro agente o el suyo propio: mi papel
fue pedir la verificación, revisar el resultado y decidir qué corregir.

### Caso 1: la IA inventó un requisito que el cliente contradijo

- **Fase:** requisitos (semana 3).
- **Qué propuso la IA:** en HU-07, que la herramienta decidiera sola si una prueba que falla está mal escrita o
  encontró un error real. También propuso un RNF de «máximo 20 pruebas por función».
- **Qué estaba mal:** el cliente había dicho lo contrario: «Debería decidir una persona del equipo, no la
  herramienta». Y del límite solo dijo «prefiero 20 buenas a 200», sin decir que fuera por función.
- **Cómo lo detecté:** comparé cada requisito con la transcripción de la entrevista, frase por frase.
- **Qué hice:** HU-07 ahora muestra el valor esperado, el obtenido y la regla, para que decida la persona. El RNF
  de 20 pruebas se quitó y la duda pasó a la pregunta P-07. Evidencia: prompt 3 y prompt 4 de la bitácora del
  [documento de requisitos](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo2_requisitos_y_bitacora.docx),
  que entró al repositorio en el commit
  [7904272](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/7904272).

### Caso 2: el diseño citaba requisitos e historias que no existían

- **Fase:** diseño (semana 4).
- **Qué propuso la IA:** un documento de diseño con identificadores RNF-01 a RNF-06 y cinco historias HU-01 a
  HU-05 inventadas. En los diagramas, el desarrollador integraba el PR.
- **Qué estaba mal:** no coincidían con mis requisitos. Mi RNF-01 es el tiempo de ejecución, no la privacidad, y
  tengo 10 historias, no 5. Además faltaba el actor Líder del equipo, que según HU-08 es quien aprueba la
  integración. El flujo también ejecutaba las pruebas después de aceptarlas, cuando HU-07 pide ejecutarlas
  antes.
- **Cómo lo detecté:** le pasé al asistente mi documento de requisitos de la semana 3 y le pedí revisar las HU.
  La comparación RNF por RNF, historia por historia y actor por actor mostró las diferencias.
- **Qué hice:** corregí la matriz, los diagramas, el modelo y los comandos. Queda registrado en la ficha 5 del
  [documento de diseño](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo3_diseno_y_adr.docx),
  commit [7904272](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/7904272).

### Caso 3: la revisión de seguridad de la IA no vio que `ENV~1` abre el `.env`

- **Fase:** código y revisión de seguridad (semana 6).
- **Qué propuso la IA:** un agente revisor dio 12 hallazgos sobre `filtrar_envio`, y 8 de ellos los demostró con una entrada
  concreta, como que pasaban `papeleria.db-wal` o `.env::$DATA`. Pero dio su revisión por completa.
- **Qué estaba mal:** en Windows, el nombre corto 8.3 `ENV~1` abre el `.env` real, y
  `filtrar_envio(["ENV~1"], ["ENV~1"])` lo dejaba pasar.
- **Cómo lo detecté:** no lo vio el agente revisor, sino el asistente principal (Claude Code) al verificar los
  hallazgos del revisor. Creó un `.env` de prueba: `dir /x` mostró el nombre `ENV~1` y `cat ENV~1` devolvió su
  contenido. Decidí corregirlo junto con los demás hallazgos reales.
- **Qué hice:** la función rechaza ahora los nombres cortos y las rutas con `:`, con pruebas de abuso nuevas.
  Commit [cc0d40c](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/cc0d40c); está en la sección 3
  de [revision_seguridad.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/revision_seguridad.md).

### Caso 4: el agente que corregía metió un byte invisible en una prueba

- **Fase:** código (semana 6).
- **Qué propuso la IA:** el agente que corregía los hallazgos escribió una prueba con un carácter de escape real
  (`ESC`) dentro del archivo, en lugar del texto `\x1b`.
- **Qué estaba mal:** la prueba pasaba, pero ese byte no se ve en el editor ni en el diff, así que nadie podía
  revisarla.
- **Cómo lo detecté:** en la revisión del diff de la rama antes de integrarla: el mismo asistente lo vio en su
  diff y `grep` confirmó el byte. Yo aprobé la integración después de esa revisión.
- **Qué hice:** lo cambié por el texto `\x1b` antes de subir el commit
  [bd7d16f](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/bd7d16f), y lo anoté en la entrada 10
  de la [bitácora](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/bitacora_ia.md).

### Caso 5: las pruebas de la IA pasaban, pero no detectaban un error

- **Fase:** pruebas (semana 7).
- **Qué propuso la IA:** 15 pruebas generadas a partir de la regla y de la tabla de casos. Todas pasaban, pero
  una tenía una aserción que nunca podía fallar sola y otra repetía lo que ya cubrían cuatro casos.
- **Qué estaba mal:** introduje a propósito el error M6, que decide «sin pruebas» antes de validar los datos. Con
  ese error, `codigo_salida_ejecucion(0, 1, 85.0)` devolvía 1 en lugar de `ValueError`, y pasaban las 86 pruebas.
- **Cómo lo detecté:** rompiendo el código a propósito con 14 errores, uno a la vez, con un script que escribió
  el asistente, y revisando cada prueba con las tres preguntas. Los resultados están en el registro.
- **Qué hice:** agregué el caso C-48, quité la aserción redundante y descarté la prueba repetida. Las pruebas
  generadas están en el commit [7a8e07d](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/7a8e07d)
  y la revisión en [86d321f](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/86d321f). Detalle en
  las secciones 2 y 3 de [registro_pruebas.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/registro_pruebas.md).

## 5. Estado final del sistema

**Arquitectura:** CLI en Python dentro del repositorio, elegida frente a una extensión de IDE y a una aplicación
web en el ADR-001 por privacidad y control humano. El ADR y los diagramas C4 están en el
[documento de diseño](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo3_diseno_y_adr.docx).
El código implementa las reglas como funciones del paquete
[asistente/](https://github.com/Neteru-Star/asistente-pruebas-pedido/tree/main/asistente).

**Funcionalidades terminadas** (historias Must de la semana 3):

| Historia | Estado |
|---|---|
| HU-10 Solo se envían archivos permitidos | Terminada: `filtrar_envio`, con 44 pruebas incluidas las de abuso |
| HU-06 Aceptar, editar o descartar cada prueba | Terminada como regla: `decidir` y `pruebas_para_enviar` |
| HU-01, HU-02 y HU-04 Recibir pruebas propuestas de descuentos, stock y redondeo | Pendientes: dependen del cliente de la API de IA |

También están terminadas, como reglas, HU-05 (frase obligatoria, Should) y HU-09 (código de salida de la
ejecución, Should).

**Pruebas:** 87 pruebas en [tests/](https://github.com/Neteru-Star/asistente-pruebas-pedido/tree/main/tests),
con 100 % de cobertura del paquete `asistente` (75 sentencias). La última ejecución del pipeline,
[46031011373](https://github.com/Neteru-Star/asistente-pruebas-pedido/actions/runs/46031011373), pasó en Windows, macOS y Linux.

**Pendientes:** el comando `python -m asistente` y sus subcomandos, el cliente de la API de IA y la creación del
PR. No se hicieron porque falta elegir una API con plan gratuito o para estudiantes (pregunta P-09, sin
respuesta), y sin ella HU-01, HU-02 y HU-04 no se pueden cumplir. También están pendientes la revisión del
contenido de los archivos y los enlaces simbólicos ([pendientes del informe de seguridad](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/revision_seguridad.md#4-pendientes)).

## 6. Reflexión ética y legal

| Principio | Decisión en mi proyecto | Evidencia |
|---|---|---|
| Datos personales (Ley 1581 de 2012) | La base real tiene unos 200 clientes con datos personales, y la herramienta existe para que nunca salgan hacia una IA externa sin autorización de sus titulares. `filtrar_envio` bloquea el `.env`, las bases de datos, sus archivos auxiliares y los nombres ambiguos en Windows. Las pruebas usan solo datos sintéticos («Cliente Prueba 1», teléfono 300 000 0001). La entrevista se usó con autorización y sin el nombre del compañero | [archivos.py](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/asistente/archivos.py), [conftest.py](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/tests/conftest.py), [.gitignore](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/.gitignore) |
| Sesgo | Si la IA escribe pruebas leyendo el código, puede dar por bueno un error existente, como el stock en −40. Por eso los esperados salen de la regla: el agente que escribió las pruebas no pudo abrir el código. La IA revisora también exageró la severidad de un hallazgo; lo corregí al verificarlo | [registro_pruebas.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/registro_pruebas.md), [revision_seguridad.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/revision_seguridad.md) |
| Transparencia | Cada prueba propuesta debe tener una frase en español que diga qué comprueba (HU-05), y `decidir` no deja aceptar una prueba sin frase. El README declara el uso de IA, la bitácora registra cada decisión y el historial guarda las pruebas de la IA antes de revisarlas | [revisiones.py](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/asistente/revisiones.py), [README](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/README.md), [commit 7a8e07d](https://github.com/Neteru-Star/asistente-pruebas-pedido/commit/7a8e07d) |
| Responsabilidad | La IA propone y una persona decide: el desarrollador acepta, edita o descarta cada prueba (HU-06), el líder aprueba el PR (HU-08) y la IA no modifica el código de la aplicación (RNF-07). Si un error llega a la papelería, responde el equipo, no la herramienta | [ADR-001](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/docs/modulo3_diseno_y_adr.docx), [pruebas.yml](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/.github/workflows/pruebas.yml) |
| Propiedad intelectual y política de uso | El código se publica con licencia MIT a mi nombre. Usé Claude conforme a sus condiciones de uso, que conviene releer antes de usar la herramienta en un proyecto comercial. Declaro el uso de IA en cada entrega, como pide el seminario | [LICENSE](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/LICENSE), [bitácora](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/bitacora_ia.md) |

**El dilema:** para que la IA proponga buenas pruebas necesita ver el código y datos, pero los datos reales son
de clientes de la papelería que nunca autorizaron que se enviaran a un proveedor externo. Enviar todo daba
mejores pruebas, y no enviar nada hacía inútil la herramienta. Lo resolví con una lista permitida de rutas
exactas: solo sale el código de pedidos e inventario y datos inventados, nunca la base real ni las claves. El
cliente aceptó esa condición en RNF-04. El costo es que la IA trabaja con datos sintéticos que pueden no tener
los casos raros de los reales, y por eso pedí datos con tildes, ñ, apóstrofos y valores en cero.

## 7. Aprendizajes

Ahora sé convertir una entrevista en requisitos verificables, comparar arquitecturas con una matriz ponderada y
escribir un ADR. También sé escribir el contrato y las pruebas antes del código, revisar seguridad con un linter
y un segundo revisor, y diseñar casos con particiones, límites y tablas de decisión.

Confié de más en la IA en el diseño: aceptó identificadores de requisitos que sonaban bien y que no existían, y
solo lo vi al compararlos con mi documento. También confié en una suite en verde hasta que rompí el código a
propósito y vi que un error pasaba sin que ninguna prueba fallara.

Lo que haría distinto: darle a la IA mis documentos anteriores desde el primer prompt de cada fase, escribir yo
al menos un caso de error antes de pedir pruebas y romper el código desde la primera semana de pruebas. Si la IA
que usé dejara de existir, podría mantener el código: son unas 220 líneas con docstrings, el contrato en el
README y 87 pruebas que dicen qué debe hacer cada función.

## 8. Anexos

- Bitácora de uso de IA: [bitacora_ia.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/bitacora_ia.md)
- Documentos de cada módulo: [docs/](https://github.com/Neteru-Star/asistente-pruebas-pedido/tree/main/docs)
- Informe de revisión de seguridad: [revision_seguridad.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/revision_seguridad.md)
- Registro de pruebas: [registro_pruebas.md](https://github.com/Neteru-Star/asistente-pruebas-pedido/blob/main/registro_pruebas.md)
- Pipeline: [GitHub Actions](https://github.com/Neteru-Star/asistente-pruebas-pedido/actions), última ejecución [46031011373](https://github.com/Neteru-Star/asistente-pruebas-pedido/actions/runs/46031011373)
