# Bitácora de uso de IA

Proyecto: Pruebas asistidas por IA para el módulo de pedidos
Estudiante: David Felipe Deulufeutt Cortinez
Funcionalidad: HU-10 Enviar al asistente solo los archivos de la lista permitida
Asistente usado: Claude Code (modelo Claude Opus 5.5), en modo agente, desde la aplicación de escritorio de Claude

## Entradas

### Entrada 1

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Prompt: «empezmos con la HU-10, como me recomendarias ponerle al repo». Al
  escribir el contrato, el asistente preguntó qué hacer con un archivo que no está en la lista permitida y
  no es prohibido, y sugirió omitirlo sin error.
- **Decisión:** Aceptada
- **Por qué:** El escenario 1 de HU-10 dice que «solo se envían esos archivos». Lanzar un error obligaría al
  desarrollador a limpiar la selección a mano sin ganar seguridad, porque el archivo omitido de todas formas no
  sale.
- **Verificación:** Las pruebas `test_envia_solo_los_archivos_de_la_lista_permitida` (omite `app/reportes.py`)
  y `test_nombre_parecido_a_uno_permitido_no_se_envia` pasan con la implementación.
- **Commit relacionado:** e1b6ba6 «Pruebas de la lista permitida de HU-10 (en rojo)»

### Entrada 2

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** El asistente sugirió bloquear también las variantes de `.env` (`.env.local`,
  `.env.example`), en cualquier carpeta y con cualquier combinación de mayúsculas.
- **Decisión:** Aceptada
- **Por qué:** RNF-04 exige que ningún contenido del `.env` llegue a la IA. Una variante como `.env.local` suele
  tener las mismas claves, y en Windows `.ENV` y `.env` son el mismo archivo.
- **Verificación:** La prueba parametrizada `test_variantes_de_env_tambien_se_bloquean` cubre `config/.env`,
  `.ENV`, `.env.local` y `.env.example`, y los cuatro casos pasan.
- **Commit relacionado:** e1b6ba6 «Pruebas de la lista permitida de HU-10 (en rojo)»

### Entrada 3

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** El asistente sugirió que la lista permitida aceptara patrones como `pedidos/*.py`
  en lugar de rutas exactas.
- **Decisión:** Rechazada
- **Por qué:** Con rutas exactas se sabe con precisión qué sale hacia la API, que es lo que protege RNF-04. Con un
  patrón, un archivo nuevo de la carpeta se enviaría sin que nadie lo hubiera revisado.
- **Verificación:** El contrato del README lo deja como supuesto, y
  `test_nombre_parecido_a_uno_permitido_no_se_envia` comprueba que `app/pedidos.py.bak` no coincide con
  `app/pedidos.py`.
- **Commit relacionado:** e1b6ba6 «Pruebas de la lista permitida de HU-10 (en rojo)»

### Entrada 4

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** El asistente escribió las pruebas de rutas de Windows con cadenas como
  `"app\pedidos.py"`. Al correr `pytest` apareció `SyntaxWarning: invalid escape sequence '\p'`.
- **Decisión:** Aceptada con cambios
- **Por qué:** La prueba funcionaba por casualidad: Python deja `\p` tal cual porque no es un escape válido,
  pero con otra letra, como `\n`, el valor habría cambiado sin aviso. Se cambiaron por cadenas crudas
  (`r"app\pedidos.py"`) en un commit aparte, sin tocar lo que la prueba comprueba.
- **Verificación:** Con `python -W error` el archivo de pruebas ya no da avisos, y las pruebas siguieron en rojo
  porque la función todavía no existía.
- **Commit relacionado:** 51a1051 «Corrige dos cadenas con barra invertida en las pruebas»

### Entrada 5

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Con el contrato y las pruebas como contexto, el asistente propuso la implementación
  de `filtrar_envio`: normalizar cada ruta, lanzar `ArchivoProhibidoError` si es prohibida y devolver las
  permitidas sin repetidas y en orden.
- **Decisión:** Aceptada
- **Por qué:** Cumple el contrato y respeta el diseño: es la lista permitida del comando `archivos` y no toca
  el código de la aplicación (RNF-07).
- **Verificación:** `pytest`: 12 pruebas pasan. Revisé que el error se lance antes de devolver nada, como pide
  el escenario 2 de HU-10.
- **Commit relacionado:** 92a51d2 «Implementa filtrar_envio para HU-10 (pruebas en verde)»

### Entrada 6

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Para el refactor, el asistente propuso: (1) sacar a `_normalizar` la limpieza de
  rutas repetida, (2) pasar `.env` y las extensiones de base de datos a constantes y (3) reemplazar la limpieza
  manual por `pathlib.PurePosixPath`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Apliqué 1 y 2 y descarté el 3, porque un refactor no debe cambiar el comportamiento:
  `PurePosixPath` convierte `app//pedidos.py` en `app/pedidos.py`, y eso no está en el contrato.
- **Verificación:** Las 12 pruebas pasan sin modificarlas (`git diff -- tests` vacío). Comprobé en Python que
  `PurePosixPath("app//pedidos.py")` devuelve `app/pedidos.py`.
- **Commit relacionado:** c97bf66 «Refactor de filtrar_envio sin cambiar su comportamiento»

## Semana 6: revisión de código y seguridad

### Entrada 7

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Segunda revisión con un agente revisor independiente de Claude Code, que solo podía
  leer. Prompt: «Actúa como revisor de código y seguridad de un equipo Python. NO modifiques ningún archivo: solo
  lee y reporta. Contexto: el repositorio está en C:\Users\User\Escritorio\asistente-pruebas-pedido (commit
  c3066d7). Es una CLI en Python que, antes de enviar código a una API de IA externa, filtra los archivos con una
  lista permitida. Su objetivo de seguridad (RNF-04) es que ningún contenido del archivo .env ni de la base de
  datos real (unos 200 clientes) llegue a la IA. Revisa asistente/archivos.py, tests/test_archivos.py,
  .gitignore, requirements.txt, pytest.ini y README.md. Tarea: revisa el código con estos criterios: 1.
  Corrección y pruebas: ¿la función cumple el contrato del README? ¿Faltan casos límite o de abuso en las
  pruebas? 2. Diseño y legibilidad: nombres, valores mágicos, duplicación, docstrings. 3. Seguridad: inyección,
  secretos (código, historial de git, .gitignore, .env.example), contraseñas, control de acceso (¿se puede saltar
  el filtro?), dependencias (existen, son necesarias, tienen versión fijada). Formato: una tabla con Id (IA-01,
  IA-02...), archivo y línea, problema, categoría (OWASP o tipo), severidad (alta, media o baja) y corrección
  propuesta. Separa la tabla en dos partes: «Problemas seguros», los que puedes demostrar con el código, y
  «Sospechas», los que dependen de supuestos que no puedes comprobar. Para cada problema seguro incluye una
  entrada concreta que lo demuestre. Restricciones: no inventes líneas ni funciones que no existan; cita el
  número de línea real. Si un criterio no aplica, dilo con su razón. Máximo 12 hallazgos, ordenados por
  severidad. Tu respuesta final debe ser solo el informe, en español.»
- **Decisión:** Aceptada con cambios
- **Por qué:** Los 8 problemas seguros se reprodujeron, así que se aceptaron, pero IA-01 bajó de alta a media: solo
  expone datos si el archivo también está en la lista permitida. Las sospechas IA-09, IA-10 e IA-11 quedaron como
  pendientes porque dependen de la CLI que leerá los archivos, que todavía no existe.
- **Verificación:** Ejecuté en Python la entrada de cada hallazgo (por ejemplo, `papeleria.db-wal` y `.env::$DATA`
  pasaban el filtro) y las dos versiones alteradas de IA-04, que pasaban las 12 pruebas. La clasificación completa
  está en la sección 3 de [revision_seguridad.md](revision_seguridad.md).
- **Commit relacionado:** c3066d7 (commit revisado)

### Entrada 8

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** El asistente preguntó si corregir todos los hallazgos reales (IA-01 a IA-08, IA-12 y el
  nombre corto `ENV~1`) o solo los de severidad alta y media.
- **Decisión:** Aceptada: corregir todos los reales, uno por commit y con pruebas de abuso nuevas.
- **Por qué:** La rúbrica pide corregir todos los problemas reales, y cada uno se corrige con poco código. Dejar los
  de severidad baja habría dejado, por ejemplo, el `TypeError` sin control.
- **Verificación:** Después de cada commit corrí `pytest` y `ruff check .`. Al final pasan 44 pruebas (32 nuevas),
  ninguna de las 12 originales cambió y ruff no da avisos.
- **Commit relacionado:** 88344e4 a 745b5d9 (un commit por hallazgo)

### Entrada 9

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Para IA-05, el revisor propuso escribir la ruta en el mensaje con `{ruta!r}`.
- **Decisión:** Rechazada
- **Por qué:** `{ruta!r}` cambia el mensaje a `El archivo '.env' no se puede enviar`, con comillas, y haría fallar
  `test_seleccion_con_env_no_envia_nada_e_indica_el_archivo`. Para que pasara habría que modificar una prueba
  existente, cosa que las reglas prohíben. En su lugar, los caracteres de control se muestran como `?`, y el
  mensaje de las rutas normales no cambia.
- **Verificación:** La prueba nueva `test_mensaje_de_error_no_incluye_caracteres_de_control` comprueba el mensaje
  exacto, y la prueba de `.env` sigue pasando sin cambios.
- **Commit relacionado:** bd7d16f «Quita caracteres de control del mensaje de error (IA-05)»

### Entrada 10

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Las correcciones las hizo Claude Code como agente, en la rama propia
  `revision/semana6`, con una instrucción delimitada: corregir los hallazgos reales de la revisión, uno por
  commit, sin modificar las pruebas existentes y con pruebas de abuso nuevas.
- **Decisión:** Aceptada con cambios
- **Por qué:** En la revisión del diff apareció un defecto del propio agente: la prueba de IA-05 tenía un byte de
  escape real dentro del archivo, en lugar del texto `\x1b`. Funcionaba, pero no se podía leer ni revisar. Se
  corrigió en ese mismo commit, antes de subirlo. El resto del diff cumplía la instrucción: un commit por hallazgo
  y ninguna de las 12 pruebas originales modificada.
- **Verificación:** Revisé el diff de `main..revision/semana6` antes de integrarlo. Con `grep` confirmé que no quedan
  bytes de escape en las pruebas. Cloné la rama en una carpeta limpia y corrí los comandos del README: instalación,
  `pytest` (44 pruebas pasan), `ruff check .` (sin avisos) y `pip-audit` (sin vulnerabilidades).
- **Commit relacionado:** merge de `revision/semana6` en `main`

## Semana 7: suite de pruebas y registro de pruebas

### Entrada 11

- **Fecha:** 2026-11-21
- **Prompt o sugerencia:** Prompt: «ahora tenemos que hacer esto», con la tarea de la semana 7 y la plantilla del
  registro. El asistente propuso probar tres funciones nuevas con reglas de HU-05, HU-06 y HU-09 (`decidir`,
  `pruebas_para_enviar` y `codigo_salida_ejecucion`) además de `filtrar_envio`, y diseñó las tablas de casos con
  particiones, límites y tablas de decisión (C-01 a C-47). Antes de escribirlas me pidió decidir cuatro
  ambigüedades de las reglas.
- **Decisión:** Aceptada. Decidí las cuatro ambigüedades: «editada» sin frase también se bloquea, una frase con
  solo espacios cuenta como vacía, una propuesta vacía devuelve 0 y una ejecución sin pruebas da código 1.
- **Por qué:** Las funciones salen de los comandos `revisiones` y `ejecuciones` del diseño, así que respetan el
  ADR. Las reglas de descuentos de la papelería son código de la aplicación, que la herramienta no modifica
  (RNF-07). Las ambigüedades se decidieron antes de las pruebas, porque la regla es el oráculo.
- **Verificación:** Comparé cada esperado de la tabla con el texto de HU-05, HU-06, HU-09 y RNF-05: por ejemplo,
  C-13 da 8 por «acepto 7, edito 1 y descarto 2» y C-18 copia «faltan 3 pruebas por decidir». Las tablas se
  guardaron antes de generar las pruebas.
- **Commit relacionado:** 067bdca «Reglas y tablas de casos de las cuatro funciones (registro de pruebas)»

### Entrada 12

- **Fecha:** 2026-11-21
- **Prompt o sugerencia:** Un agente de Claude Code generó las pruebas. Prompt (primera parte): «Actúa como
  ingeniero de pruebas Python. [...] Contexto: lee SOLO el archivo registro_pruebas.md, sección 1. Tiene la regla
  completa (el oráculo) y la tabla de casos (C-01 a C-39) de tres funciones. NO abras asistente/revisiones.py ni
  asistente/ejecuciones.py: los esperados deben salir de la regla y de la tabla, nunca del código. [...] Tarea 1:
  escribe las pruebas pytest en dos archivos nuevos: tests/test_revisiones.py (C-01 a C-22) y
  tests/test_ejecuciones.py (C-23 a C-39). Requisitos: usa @pytest.mark.parametrize con un comentario por fila que
  diga el Id del caso [...]; asserts con valores exactos y esperados fijos escritos a mano; nada de assert x is not
  None ni de calcular el esperado con la misma lógica de la función; pytest.raises con el tipo de error exacto y,
  cuando la regla da el mensaje, match con ese mensaje; pytest.approx si comparas decimales. [...] si una prueba
  falla NO cambies su esperado para que pase: déjala como está y repórtala.»
- **Decisión:** Aceptada con cambios
- **Por qué:** Las 15 pruebas cubrían los 39 casos con esperados de la regla, pero tenían una aserción redundante y
  una prueba redundante, y la IA señaló dos dudas: si el tabulador cuenta como espacio (se agregó C-49) y un caso
  sin cubrir con 0 pruebas. Al romper el código, el error M6 no hizo fallar ninguna prueba, y por eso se agregó
  C-48. La revisión completa está en la sección 2 de [registro_pruebas.md](registro_pruebas.md).
- **Verificación:** Revisé cada prueba con las tres preguntas. Introduje 14 errores a propósito, uno a la vez, y
  todos hacen fallar al menos una prueba (sección 3 del registro). `pytest -v` pasa 87 pruebas y ningún esperado
  se cambió para que pasara.
- **Commit relacionado:** 7a8e07d (pruebas tal como llegaron) y 86d321f «Revisión de las pruebas generadas por la
  IA»

### Entrada 13

- **Fecha:** 2026-11-21
- **Prompt o sugerencia:** En el mismo prompt: «Tarea 2: genera datos de prueba sintéticos y úsalos en un fixture
  de pytest en tests/conftest.py. Contexto local: propuestas de pruebas para el módulo de pedidos de una papelería
  de Neiva (Huila, Colombia), con productos y precios en pesos colombianos. [...] Incluye casos difíciles: tildes,
  ñ [...], apóstrofo, una explicación vacía, una con solo espacios, y un valor en cero [...]. Si incluyes clientes,
  deben ser ficticios («Cliente Prueba 1») con teléfonos ficticios del tipo 300 000 0000; nada de personas reales.»
- **Decisión:** Aceptada con cambios
- **Por qué:** Las 8 propuestas tienen contexto local y todos los casos difíciles pedidos. Se descartaron los
  fixtures `clientes_ficticios` y `productos_papeleria` porque ninguna prueba los usaba.
- **Verificación:** Revisé que el cliente sea ficticio («Cliente Prueba 1», 300 000 0001) y que no haya nombres de
  personas reales. Conté a mano 4 aceptadas, 1 editada y 3 descartadas: el esperado 5 de la prueba que usa el
  fixture sale de la regla de HU-06 aplicada a esos datos.
- **Commit relacionado:** 86d321f «Revisión de las pruebas generadas por la IA»

## Semana 10: informe final y sustentación

### Entrada 14

- **Fecha:** 2026-11-27
- **Prompt o sugerencia:** Le pasé al asistente la tarea del proyecto integrador y la plantilla del informe final.
  El asistente propuso crear el pipeline de GitHub Actions que pedía el diseño, reunir en `docs/` los documentos
  de los módulos 1 a 3 y redactar el borrador del informe final y de las diapositivas, con enlaces a las
  evidencias del repositorio.
- **Decisión:** Aceptada con cambios
- **Por qué:** El docente no pidió despliegue, así que la fase 6 solo tiene el pipeline de integración continua y
  el informe lo dice. Antes de subir los documentos revisé que no tuvieran correos, teléfonos ni números de
  documento. En el borrador del informe había dos cifras mal: decía 56 pruebas de `filtrar_envio` (son 44) y 120
  líneas de código (son unas 220). Las corregí contando con `pytest --collect-only` y `wc -l`.
- **Verificación:** Un script comprobó que cada archivo y cada commit enlazado en el informe existe en el
  repositorio. El pipeline corrió en GitHub Actions en Windows, macOS y Linux. Cada caso de la sección 4 tiene su
  commit y su entrada de bitácora o documento.
- **Commit relacionado:** commits de la rama `entrega/final`

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 5 |
| Aceptadas con cambios | 7 |
| Rechazadas | 2 |

## Errores que atraparon las pruebas

La implementación generada pasó las 12 pruebas al primer intento, así que ninguna prueba falló por un error de
la función. El error lo atrapó la ejecución de `pytest` en el código de las propias pruebas, que también generó el
asistente: dos rutas de Windows escritas como `"app\pedidos.py"` producían `SyntaxWarning: invalid escape
sequence '\p'`. Funcionaban por casualidad. Las corregí con cadenas crudas en un commit aparte (entrada 4), sin
cambiar lo que comprueban.

## Reflexión final

El asistente me ayudó más al convertir HU-10 en un contrato con casos límite que yo no había pensado, como
`.ENV` en mayúsculas, `.env.example` o una base de datos puesta por error en la lista permitida. También me
mostró que las decisiones de diseño aparecen antes del código: tuve que elegir si un archivo fuera de la lista
se omite o da error. Las pruebas no atraparon errores en la función, pero `pytest` sí mostró un defecto en las
pruebas generadas, y eso me enseñó a no ignorar los avisos aunque todo esté en verde. En el refactor rechacé
`pathlib` porque cambiaba el comportamiento. En la próxima funcionalidad escribiría yo al menos un caso de
error antes de pedirle pruebas al asistente, para comparar lo que propone con lo que yo esperaba.

## Errores que atraparon las pruebas en la semana 6

Las pruebas nuevas de IA-04 atraparon dos versiones defectuosas de `filtrar_envio`, que pasaban las 12 pruebas de
la semana 5. Con una función que solo bloqueaba `.db`, fallaron 7 pruebas: `papeleria.db-wal`, `.sqlite` y
`.sqlite3`. Con una función que no normalizaba la lista permitida, falló 1:
`test_lista_permitida_escrita_con_barra_invertida_tambien_se_normaliza`. Esto mostró que tener 12 pruebas en verde
no bastaba: también había que probar que fallan cuando el código está mal.

## Reflexión de la semana 6

La revisión con IA encontró problemas que mis 12 pruebas no veían, como los archivos `-wal` de SQLite, pero los
tuve que reproducir uno por uno antes de aceptarlos, y uno exageraba su severidad. Lo más útil fue buscar lo que
la IA no vio: el nombre corto `ENV~1` de Windows, que comprobé con un `.env` de prueba. También aprendí que el
agente comete errores al corregir, como el byte de escape en una prueba, y que por eso hay que revisar su diff
antes de integrarlo.

## Errores que atraparon las pruebas en la semana 7

Ninguna prueba generada falló contra el código. El error lo atrapó romper el código a propósito: con el cambio M6,
que decide «sin pruebas» antes de validar los datos, `codigo_salida_ejecucion(0, 1, 85.0)` devolvía 1 en lugar de
`ValueError`, y pasaban las 86 pruebas. Eso mostró un caso que faltaba en la tabla (C-48). Con la prueba nueva, M6
falla.

## Reflexión de la semana 7

Escribir la regla y la tabla antes de pedir las pruebas hizo que los esperados salieran de las historias y no del
código. Las decisiones más difíciles fueron las ambigüedades, como qué pasa con una prueba editada sin frase. La IA
escribió pruebas correctas, pero con redundancias, y romper el código mostró algo que ni la tabla ni la IA
cubrían: un dato imposible con 0 pruebas. Aprendí que 86 pruebas en verde no prueban nada si no fallan cuando el
código está mal.
