# Registro de pruebas: tabla de casos y pruebas de la IA

Proyecto: Pruebas asistidas por IA para el módulo de pedidos
Estudiante: David Felipe Deulufeutt Cortinez
Fecha: 2026-11-21

## 1. Tabla de casos

Los esperados salen de la regla escrita en cada sección, nunca de ejecutar el código. Cada caso tiene un
identificador (C-xx) que la prueba repite en su comentario.

### Regla: `decidir(explicacion, decision)` — una prueba sin frase no entra a la suite (HU-05, HU-06)

**Regla completa (el oráculo):** HU-05, escenario 2: «Dado que una de las 12 pruebas llega sin frase
descriptiva, cuando abro la propuesta, entonces esa prueba aparece marcada "sin descripción" y no se puede
aceptar hasta que alguien escriba la frase». HU-06: el desarrollador acepta, edita o descarta cada prueba por
separado. Con las ambigüedades resueltas: las decisiones válidas son `"aceptada"`, `"editada"` y `"descartada"`;
si la decisión es aceptada o editada y la frase está vacía o solo tiene espacios, se lanza
`PropuestaSinDescripcionError`; una prueba sin frase sí se puede descartar; cualquier otra decisión lanza
`ValueError`; si todo es válido, devuelve la decisión.

| Id | Técnica | Partición o límite | Entrada (explicacion, decision) | Esperado | Prueba que lo cubre |
|---|---|---|---|---|---|
| C-01 | Partición válida | Aceptada con frase | "rechaza pedido cuando cantidad > stock", "aceptada" | "aceptada" | test_decidir_devuelve_la_decision_cuando_es_valida |
| C-02 | Partición válida | Editada con frase | "aplica volumen y luego cupón", "editada" | "editada" | test_decidir_devuelve_la_decision_cuando_es_valida |
| C-03 | Partición válida | Descartada con frase | "verifica el redondeo", "descartada" | "descartada" | test_decidir_devuelve_la_decision_cuando_es_valida |
| C-04 | Partición válida | Descartada sin frase | "", "descartada" | "descartada" | test_decidir_devuelve_la_decision_cuando_es_valida |
| C-05 | Partición inválida | Aceptada sin frase | "", "aceptada" | PropuestaSinDescripcionError | test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase |
| C-06 | Partición inválida | Editada sin frase | "", "editada" | PropuestaSinDescripcionError | test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase |
| C-07 | Partición inválida | Frase con solo espacios | "   ", "aceptada" | PropuestaSinDescripcionError | test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase |
| C-08 | Límite | Último valor inválido de la frase: un espacio | " ", "aceptada" | PropuestaSinDescripcionError | test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase |
| C-49 | Partición inválida | Frase con tabulador y salto de línea (agregado en la revisión) | "\t\n", "editada" | PropuestaSinDescripcionError | test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase |
| C-09 | Límite | Primer valor válido de la frase: un carácter | "x", "aceptada" | "aceptada" | test_decidir_devuelve_la_decision_cuando_es_valida |
| C-10 | Partición inválida | Estado que no es decisión | "frase", "pendiente" | ValueError | test_decidir_rechaza_una_decision_que_no_es_valida |
| C-11 | Partición inválida | Decisión con mayúscula | "frase", "Aceptada" | ValueError | test_decidir_rechaza_una_decision_que_no_es_valida |
| C-12 | Partición inválida | Decisión vacía | "frase", "" | ValueError | test_decidir_rechaza_una_decision_que_no_es_valida |

**Tabla de decisión** (combina dos condiciones; «—» indica que la condición no importa):

| Regla | Decisión | ¿Frase vacía o solo espacios? | Resultado | Casos |
|---|---|---|---|---|
| R1 | aceptada | No | "aceptada" | C-01, C-09 |
| R2 | aceptada | Sí | PropuestaSinDescripcionError | C-05, C-07, C-08 |
| R3 | editada | No | "editada" | C-02 |
| R4 | editada | Sí | PropuestaSinDescripcionError | C-06, C-49 |
| R5 | descartada | — | "descartada" | C-03, C-04 |
| R6 | Otra | — | ValueError | C-10, C-11, C-12 |

**Ambigüedades encontradas:**

- HU-05 solo habla de aceptar. Se decidió que **editada** también exige la frase, porque una prueba editada entra
  a la suite igual que una aceptada (HU-06: 7 aceptadas + 1 editada = 8).
- Una frase con **solo espacios** cuenta como sin descripción.
- La pregunta pendiente P-05 de la semana 3 («¿se debe bloquear su aceptación?») se responde con el bloqueo que
  supuso HU-05.
- Al implementar se decidió que las decisiones van en minúsculas exactas: `"Aceptada"` es inválida (C-11).
- La IA que generó las pruebas preguntó si un tabulador o un salto de línea cuentan como «solo espacios». Se
  decidió que sí, porque tampoco dicen qué comprueba la prueba (C-49).

### Regla: `pruebas_para_enviar(decisiones)` — no se envía una propuesta con pruebas sin decidir (HU-06)

**Regla completa (el oráculo):** HU-06, escenario 1: «Dada una propuesta de 10 pruebas, cuando acepto 7, edito 1
y descarto 2, entonces la propuesta final queda con 8 pruebas y las 2 descartadas no aparecen». Escenario 2:
«Dada una propuesta de 10 pruebas en la que solo decidí 7, cuando intento enviarla a revisión, entonces no se
envía y se indica que faltan 3 pruebas por decidir». Con las ambigüedades resueltas: los estados válidos son
`"pendiente"`, `"aceptada"`, `"editada"` y `"descartada"`; cualquier otro lanza `ValueError`; si hay pendientes
se lanza `PruebasSinDecidirError` con «Faltan N pruebas por decidir» (en singular, «Falta 1 prueba por
decidir»); si no, devuelve cuántas están aceptadas o editadas; una propuesta vacía devuelve 0.

| Id | Técnica | Partición o límite | Entrada | Esperado | Prueba que lo cubre |
|---|---|---|---|---|---|
| C-13 | Partición válida | Todas decididas, mezcla (HU-06 esc. 1) | 7 aceptada, 1 editada, 2 descartada | 8 | test_pruebas_para_enviar_cuenta_aceptadas_y_editadas |
| C-14 | Partición válida | Todas descartadas | 3 descartada | 0 | test_pruebas_para_enviar_cuenta_aceptadas_y_editadas |
| C-15 | Límite | Propuesta vacía | [] | 0 | test_pruebas_para_enviar_cuenta_aceptadas_y_editadas |
| C-16 | Límite | Primer valor que entra: una sola | 1 aceptada | 1 | test_pruebas_para_enviar_cuenta_aceptadas_y_editadas |
| C-17 | Límite | Una editada, ninguna aceptada | 1 editada, 1 descartada | 1 | test_pruebas_para_enviar_cuenta_aceptadas_y_editadas |
| C-18 | Partición inválida | Con pendientes (HU-06 esc. 2) | 6 aceptada, 1 descartada, 3 pendiente | PruebasSinDecidirError «Faltan 3 pruebas por decidir» | test_pruebas_para_enviar_no_envia_si_faltan_pruebas_por_decidir |
| C-19 | Límite | Primer valor con pendientes: una | 2 aceptada, 1 pendiente | PruebasSinDecidirError «Falta 1 prueba por decidir» | test_pruebas_para_enviar_no_envia_si_faltan_pruebas_por_decidir |
| C-20 | Límite | Segundo valor: dos pendientes (plural) | 2 pendiente | PruebasSinDecidirError «Faltan 2 pruebas por decidir» | test_pruebas_para_enviar_no_envia_si_faltan_pruebas_por_decidir |
| C-21 | Partición inválida | Estado desconocido | "aceptada", "aprobada" | ValueError | test_pruebas_para_enviar_rechaza_un_estado_desconocido |
| C-22 | Partición inválida | Estado desconocido junto a una pendiente | "pendiente", "aprobada" | ValueError | test_pruebas_para_enviar_rechaza_un_estado_desconocido |

**Ambigüedades encontradas:**

- La propuesta vacía devuelve **0**: no hay nada pendiente ni nada que enviar, y el comando `pull-requests`
  decidirá qué hacer con 0.
- El mensaje usa **singular** con una pendiente. HU-06 solo da el ejemplo en plural («faltan 3»).
- Si hay un estado desconocido y una pendiente a la vez, gana el **ValueError** (C-22): un dato inválido se
  informa antes que una propuesta incompleta.

### Regla: `codigo_salida_ejecucion(total, fallidas, cobertura_pct, minima=70)` — la integración solo pasa si todo pasa y la cobertura alcanza el 70 % (HU-09, RNF-05)

**Regla completa (el oráculo):** HU-09, escenario 2: si una prueba falla, «no se permite integrar el cambio».
RNF-05: «Las pruebas cubren al menos el 70 % de las líneas del módulo de pedidos». Diseño, comando
`ejecuciones`: «0 todo pasa y cobertura ≥ 70 %; 1 falla una prueba o cobertura < 70 %». Con las ambigüedades
resueltas: una ejecución con 0 pruebas devuelve 1; `ValueError` si `total` o `fallidas` son negativos, si
`fallidas > total` o si la cobertura está fuera de 0 a 100.

| Id | Técnica | Partición o límite | Entrada (total, fallidas, cobertura) | Esperado | Prueba que lo cubre |
|---|---|---|---|---|---|
| C-23 | Partición válida | Todo pasa, cobertura alta (HU-09 esc. 1) | 20, 0, 85.0 | 0 | test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo |
| C-24 | Partición válida | Fallan pruebas, cobertura alta | 8, 2, 85.0 | 1 | test_integracion_falla_con_uno_si_alguna_prueba_falla |
| C-25 | Partición válida | Todo pasa, cobertura baja | 20, 0, 40.0 | 1 | test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70 |
| C-26 | Límite | Cobertura igual al mínimo | 20, 0, 70.0 | 0 | test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo |
| C-27 | Límite | Último valor bajo el mínimo | 20, 0, 69.99 | 1 | test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70 |
| C-28 | Límite | Cobertura máxima | 20, 0, 100.0 | 0 | test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo |
| C-29 | Límite | Primer valor sobre el máximo | 20, 0, 100.01 | ValueError | test_ejecucion_rechaza_datos_imposibles |
| C-30 | Límite | Cobertura mínima posible | 20, 0, 0.0 | 1 | test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70 |
| C-31 | Límite | Primer valor bajo cero | 20, 0, -0.01 | ValueError | test_ejecucion_rechaza_datos_imposibles |
| C-32 | Límite | Una sola fallida | 20, 1, 85.0 | 1 | test_integracion_falla_con_uno_si_alguna_prueba_falla |
| C-33 | Límite | Todas fallan | 20, 20, 85.0 | 1 | test_integracion_falla_con_uno_si_alguna_prueba_falla |
| C-34 | Límite | Una más que el total | 20, 21, 85.0 | ValueError | test_ejecucion_rechaza_datos_imposibles |
| C-35 | Límite | Ejecución sin pruebas | 0, 0, 85.0 | 1 | test_integracion_falla_con_uno_si_la_ejecucion_no_tiene_pruebas |
| C-36 | Límite | Una sola prueba que pasa | 1, 0, 85.0 | 0 | test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo |
| C-37 | Partición inválida | Total negativo | -1, 0, 85.0 | ValueError | test_ejecucion_rechaza_datos_imposibles |
| C-38 | Partición inválida | Fallidas negativas | 20, -1, 85.0 | ValueError | test_ejecucion_rechaza_datos_imposibles |
| C-48 | Partición inválida | Sin pruebas pero con fallidas (agregado al romper el código, M6) | 0, 1, 85.0 | ValueError | test_ejecucion_sin_pruebas_con_fallidas_es_imposible |
| C-39 | Partición válida | Mínimo distinto: 80 | 20, 0, 75.0, minima=80 | 1 | test_integracion_respeta_un_minimo_de_cobertura_distinto |

**Tabla de decisión** (tres condiciones; «—» indica que no importa):

| Regla | ¿total > 0? | ¿fallidas = 0? | ¿cobertura ≥ mínimo? | Resultado | Casos |
|---|---|---|---|---|---|
| R1 | No | — | — | 1 | C-35 |
| R2 | Sí | No | — | 1 | C-24, C-32, C-33 |
| R3 | Sí | Sí | No | 1 | C-25, C-27, C-30, C-39 |
| R4 | Sí | Sí | Sí | 0 | C-23, C-26, C-28, C-36 |

**Ambigüedades encontradas:**

- Una ejecución con **0 pruebas** devuelve 1: no hay evidencia de que el código funcione, aunque ninguna falle.
- «Al menos el 70 %» incluye el 70 exacto (C-26). No se redondea: 69,99 no alcanza (C-27).
- La validación va antes que la regla de «sin pruebas»: 0 pruebas con 1 fallida es un dato imposible y da
  `ValueError` (C-48), no 1.

### Regla: `filtrar_envio(seleccion, permitidas)` — solo salen hacia la IA los archivos permitidos (HU-10, RNF-04)

**Regla completa (el oráculo):** HU-10, escenario 1: «solo se envían esos archivos»; escenario 2: «Dado que la
selección incluye el archivo .env, [...] entonces no se envía nada y se indica que el archivo .env no se puede
enviar». RNF-04: ningún contenido del `.env` ni de la base de datos real se envía a la IA. El contrato completo,
con las decisiones de las semanas 5 y 6, está en el README.

| Id | Técnica | Partición o límite | Entrada | Esperado | Prueba que lo cubre |
|---|---|---|---|---|---|
| C-40 | Partición válida | Permitidos y no permitidos mezclados | pedidos.py, semilla.sql, reportes.py | pedidos.py, semilla.sql | test_envia_solo_los_archivos_de_la_lista_permitida |
| C-41 | Límite | Selección vacía | [] | [] | test_seleccion_vacia_no_envia_nada |
| C-42 | Partición válida | Repetidos | pedidos.py tres veces | pedidos.py una vez | test_archivo_repetido_se_envia_una_sola_vez |
| C-43 | Límite | Nombre parecido al permitido | pedidos.py.bak | [] | test_nombre_parecido_a_uno_permitido_no_se_envia |
| C-44 | Partición inválida | .env y variantes | .env, .ENV, config/.env, .env.local | ArchivoProhibidoError | test_seleccion_con_env_no_envia_nada_e_indica_el_archivo, test_variantes_de_env_tambien_se_bloquean |
| C-45 | Partición inválida | Base de datos aunque esté permitida | papeleria.db, papeleria.db-wal | ArchivoProhibidoError | test_base_de_datos_real_se_bloquea_aunque_este_en_la_lista, test_archivos_auxiliares_y_copias_de_la_base_de_datos_se_bloquean |
| C-46 | Partición inválida | Ruta ambigua en Windows | .env::$DATA, ENV~1 | ArchivoProhibidoError | test_rutas_equivalentes_en_windows_se_bloquean, test_nombre_corto_de_windows_se_bloquea |
| C-47 | Partición inválida | Entrada que no es lista | "app/pedidos.py" | TypeError | test_entradas_que_no_son_listas_de_rutas_lanzan_type_error |

**Tabla de decisión** por cada ruta de la selección:

| Regla | ¿Es prohibida? | ¿Está en la lista? | ¿Ya se agregó? | Resultado | Casos |
|---|---|---|---|---|---|
| R1 | Sí | — | — | ArchivoProhibidoError y no se envía nada | C-44, C-45, C-46 |
| R2 | No | No | — | Se omite | C-40, C-43 |
| R3 | No | Sí | No | Se agrega | C-40 |
| R4 | No | Sí | Sí | Se omite (sin repetidos) | C-42 |

**Ambigüedades encontradas:** las resolvió la semana 5 (archivo fuera de la lista se omite, `.env.example` se
bloquea, rutas exactas sin patrones) y la semana 6 (archivos auxiliares de SQLite y rutas ambiguas en Windows).
Las pruebas de esta función son las de las semanas 5 y 6 y no se generaron de nuevo.

## 2. Pruebas de la IA descartadas o corregidas

**Prompt usado:** un agente de Claude Code (Claude Opus 5.5) escribió las pruebas a partir de la sección 1 de este
registro (regla y tabla, C-01 a C-39), sin abrir `revisiones.py` ni `ejecuciones.py`. Debía usar
`@pytest.mark.parametrize` con un comentario por fila, esperados fijos, `pytest.raises` con el tipo exacto y
`pytest.approx` para decimales. El texto completo está en la entrada 12 de [bitacora_ia.md](bitacora_ia.md). Las
pruebas se guardaron sin cambios en el commit 7a8e07d y la revisión está en el commit 86d321f.

Cada prueba generada se revisó con tres preguntas: (1) ¿el esperado sale de la regla?, (2) ¿fallaría si rompo el
código?, (3) ¿cubre algo que otra no cubre? La evidencia de la pregunta 2 son los errores introducidos en la
sección 3.

| Prueba generada | (1) Regla | (2) Falla si se rompe | (3) Aporta | Decisión |
|---|---|---|---|---|
| test_decidir_devuelve_la_decision_cuando_es_valida | Sí: C-01 a C-04 y C-09 | Sí: M8 | Sí | Conservada |
| test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase | Sí: C-05 a C-08 | Sí: M3 y M4 | Sí | Corregida: se agregó C-49 |
| test_decidir_rechaza_una_decision_que_no_es_valida | Sí: C-10 a C-12 | Sí: M9 | Sí | Conservada |
| test_pruebas_para_enviar_cuenta_aceptadas_y_editadas | Sí: C-13 a C-17; 8 sale de HU-06 | Sí: M3 y M5 | Sí | Conservada |
| test_pruebas_para_enviar_no_envia_si_faltan_pruebas_por_decidir | Sí: C-18 a C-20, con el mensaje de HU-06 | Sí: M10 | Sí | Conservada |
| test_pruebas_para_enviar_rechaza_un_estado_desconocido | Sí: C-21 y C-22 | Sí: M11 | Sí, pero con una línea redundante | Corregida |
| test_propuestas_de_la_papeleria_dejan_cinco_pruebas_en_la_suite | Sí: 4 aceptadas + 1 editada en los datos | Sí: M3, M5 y M8 | Sí: usa los datos difíciles | Conservada |
| test_propuestas_de_la_papeleria_conservan_cada_decision | Sí | Sí: M8 | No | Descartada |
| test_propuesta_de_la_papeleria_sin_frase_no_se_puede_aceptar_ni_editar | Sí: R2 y R4 | Sí: M3 y M4 | Sí: editada con solo espacios | Conservada |
| test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo | Sí: C-23, C-26, C-28, C-36 | Sí: M1 | Sí | Conservada |
| test_integracion_falla_con_uno_si_alguna_prueba_falla | Sí: C-24, C-32, C-33 | Sí: M12 | Sí | Conservada |
| test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70 | Sí: C-25, C-27, C-30 | Sí: M2 | Sí | Conservada |
| test_integracion_falla_con_uno_si_la_ejecucion_no_tiene_pruebas | Sí: C-35 | Sí: M13 | Sí | Conservada |
| test_integracion_respeta_un_minimo_de_cobertura_distinto | Sí: C-39 | Sí: M14 | Sí | Conservada |
| test_ejecucion_rechaza_datos_imposibles | Sí: C-29, C-31, C-34, C-37, C-38 | Sí: M7, pero no M6 | Sí | Conservada; se agregó una prueba nueva para M6 |
| Fixtures `clientes_ficticios` y `productos_papeleria` | No aplica | No: ninguna prueba los usa | No | Descartados |

Detalle de las pruebas corregidas o descartadas:

| Prueba generada | Decisión | Por qué | En su lugar |
|---|---|---|---|
| test_pruebas_para_enviar_rechaza_un_estado_desconocido: `assert not isinstance(error.value, PruebasSinDecidirError)` | Corregida | Redundante: `PruebasSinDecidirError` no hereda de `ValueError`, así que `pytest.raises(ValueError)` ya falla si sale ese error. La línea nunca podía fallar sola | Solo `pytest.raises(ValueError)` |
| test_propuestas_de_la_papeleria_conservan_cada_decision | Descartada | Redundante: comprueba que `decidir` devuelve la decisión, lo mismo que C-01 a C-04, y con los mismos datos que la prueba de las 5 que entran | Nada: lo cubren C-01 a C-04 y test_propuestas_de_la_papeleria_dejan_cinco_pruebas_en_la_suite |
| Fixtures `clientes_ficticios` y `productos_papeleria` | Descartados | Datos que ninguna prueba usaba | El cliente ficticio y los productos quedan dentro de las frases de las propuestas |
| test_decidir_rechaza_aceptar_o_editar_una_prueba_sin_frase | Corregida | La IA señaló que la tabla no decía si un tabulador o un salto de línea son «solo espacios» | Fila nueva C-49: `"\t\n"` con «editada» da PropuestaSinDescripcionError |
| test_ejecucion_rechaza_datos_imposibles | Conservada, con un caso faltante | El error M6 no la hacía fallar | Prueba nueva test_ejecucion_sin_pruebas_con_fallidas_es_imposible (C-48) |

Ninguna prueba falló contra el código, y ningún esperado se ajustó para que pasara.

## 3. Romper el código a propósito

Cada error se introdujo solo, se corrió `pytest` y se deshizo con `git restore`.

| Cambio introducido | Archivo y línea | ¿Alguna prueba falló? | Qué hice |
|---|---|---|---|
| M1: `>=` por `>` en la cobertura | ejecuciones.py:36 | Sí: test_integracion_pasa_con_cero_si_todo_pasa_y_cobertura_alcanza_el_minimo[20-0-70.0] (C-26) | Nada: la suite protege el límite |
| M2: porcentaje mínimo de 70 a 60 | ejecuciones.py:3 | Sí: test_integracion_falla_con_uno_si_la_cobertura_no_alcanza_el_70[69.99] (C-27) | Nada |
| M3: «editada» ya no entra a la suite | revisiones.py:6 | Sí: 6 pruebas, entre ellas C-06, C-13 y C-17 | Nada |
| M4: quitar `.strip()` (los espacios cuentan como frase) | revisiones.py:34 | Sí: C-07, C-08, C-49 y la prueba con datos | Nada |
| M5: `pruebas_para_enviar` devuelve siempre 0 | revisiones.py:66 | Sí: C-13, C-16, C-17 y la prueba con datos | Nada |
| M6: decidir «sin pruebas» antes de validar los datos | ejecuciones.py:27 | **No: pasaron las 86 pruebas** | Agregué C-48 y test_ejecucion_sin_pruebas_con_fallidas_es_imposible; ahora falla |
| M7: aceptar cobertura hasta 100,5 | ejecuciones.py:31 | Sí: test_ejecucion_rechaza_datos_imposibles[20-0-100.01] (C-29) | Nada |
| M8: `decidir` devuelve siempre «aceptada» | revisiones.py:38 | Sí: C-02, C-03, C-04 y la prueba con datos | Nada |
| M9: `decidir` solo rechaza la decisión vacía | revisiones.py:32 | Sí: C-10 y C-11 | Nada |
| M10: el error de pendientes solo con más de 3 | revisiones.py:64 | Sí: C-18 y C-20 | Nada |
| M11: `pruebas_para_enviar` acepta cualquier estado | revisiones.py:58 | Sí: C-21 y C-22 | Nada |
| M12: ignorar las pruebas fallidas | ejecuciones.py:36 | Sí: C-24, C-32 y C-33 | Nada |
| M13: una ejecución sin pruebas devuelve 0 | ejecuciones.py:34 | Sí: C-35 | Nada |
| M14: ignorar el mínimo recibido y usar siempre 70 | ejecuciones.py:36 | Sí: C-39 | Nada |

## 4. Datos de prueba

**Origen:** sintéticos, generados con IA por el mismo agente que escribió las pruebas (entrada 13 de la
bitácora), y revisados antes de usarlos. Están en el fixture `propuestas_papeleria` de `tests/conftest.py`.
Confirmo que no hay datos de personas reales: el único cliente es «Cliente Prueba 1», con el teléfono ficticio
300 000 0001.

**Contexto local:** propuestas de pruebas para el módulo de pedidos de una papelería de Neiva (Huila), con
productos como el cuaderno de diseño, el lápiz HB y la resma de papel carta, y precios en pesos colombianos
($8.500, $15.900, $22.000).

**Casos difíciles incluidos:** tildes («cupón», «diseño»), ñ («caja de colores para niño»), apóstrofo (tienda
«D'Luna»), una frase vacía, una frase con solo espacios, un valor en cero («pedido de 0 unidades») y las comillas
latinas «».
