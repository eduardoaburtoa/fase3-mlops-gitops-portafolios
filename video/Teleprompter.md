# Entrevista con voz propia

Eduardo Aburto Angulo · Fase III · Versión actualizada: 28 de noviembre de 2026.

Guion para grabación personal. Integra la revisión documental, la trazabilidad y la validación final publicadas en GitHub. Los resultados de laboratorio y las proyecciones de negocio se distinguen explícitamente.

**Duración objetivo: 6:40.** Dieciséis bloques de 25 segundos. Los tiempos son una pauta de ensayo, no mediciones de una grabación. Lee la pregunta al cambiar de lámina y responde mirando a cámara. Cada [pausa] dura aproximadamente un segundo. Ajusta la velocidad en el ensayo, sin acelerar las cifras. El video sintético publicado permanece identificado hasta recibir y verificar el MP4 personal.

## Lámina 1 — Qué problema resuelvo

**00:00–00:25**
Soy Eduardo Aburto Angulo, banquero patrimonial sénior, con veinte años en banca. [pausa] Mi proyecto es un asistente para preparar revisiones de portafolio. Quiero llegar a cada conversación con señales claras y argumentos que pueda explicar. La IA no sustituye el criterio del banquero; lo aumenta.

**00:25–00:50**
El problema es priorizar la revisión sin confundir una noticia con una orden. [pausa] El modelo identifica noticias financieras negativas en inglés. Esa señal inicia análisis; no autoriza comprar ni vender. Mi responsabilidad sigue siendo revisar el contexto, la idoneidad y el impacto neto para el cliente.

## Lámina 2 — Cómo integré la solución

**00:50–01:15**
Conservé la SVM calibrada de Actividad 6 y el umbral cero punto veinte. [pausa] FastAPI define contratos de entrada y salida; Docker empaqueta el servicio. MLflow registra el modelo y sus métricas. Streamlit facilita la lectura de resultados. Cada componente responde a una necesidad de operación verificable.

**01:15–01:40**
No empecé desde cero. Actividades cuatro y cinco aportaron comparación y seguimiento; la seis, evaluación. Fase dos integró la API y Docker; actividades ocho y nueve añadieron observabilidad y gobierno. [pausa] Documenté esa cadena por commits. En esta fase conservé el modelo y el umbral; no los reajusté con el test.

## Lámina 3 — Qué ocurre con un cambio

**01:40–02:05**
La automatización verifica datos y código: hashes, etiquetas, identificadores, posiciones simuladas, autenticación y entradas inválidas. [pausa] Las nueve pruebas aprobaron. También comprobé que el modelo recargado desde MLflow conserva sus probabilidades. Git versiona el código y la configuración; el hash identifica el modelo. Si la validación falla, no hay despliegue.

**02:05–02:30**
Con la validación aprobada, construyo una imagen identificada por commit y verifico salud y versión. [pausa] Las seis ramas de mejora se integraron después de sus pruebas; la ejecución final también aprobó validación y despliegue. Es un ejecutor temporal: acredita el proceso, no alojamiento permanente ni alta disponibilidad bancaria.

## Lámina 4 — Qué resultados puedo defender

**02:30–02:55**
Reevalué cuatrocientas cincuenta y dos noticias. La exactitud fue noventa y dos punto veintiséis por ciento; el F uno, cero punto setenta y cuatro, y el área bajo la curva, cero punto noventa y cinco. [pausa] Diez falsos negativos omitieron señales; veinticinco falsos positivos añadieron revisiones. Esos errores importan más que una cifra aislada.

**02:55–03:20**
El recall fue ochenta y tres punto sesenta y uno por ciento y la precisión, sesenta y siete punto once. [pausa] La meta histórica conjunta exigía recall de noventa por ciento; no se alcanzó. Tampoco demostré rentabilidad en fondos mexicanos: una noticia negativa y la pérdida de un fondo son fenómenos distintos.

## Lámina 5 — Cómo respondí a incidentes

**03:20–03:45**
Probé un candidato sin salud y un retardo de cuatrocientos milisegundos. El primero fue rechazado; el segundo activó rollback tras dos ventanas fuera del objetivo. [pausa] Los logs correlacionan solicitudes y la auditoría registra despliegue, rechazo y recuperación. Es trazabilidad local, todavía sin almacenamiento inmutable ni trazas distribuidas.

**03:45–04:10**
El percentil noventa y cinco se recuperó de unos cuatrocientos veintiséis a seis punto seis milisegundos. [pausa] La reconciliación evita recrear un contenedor sano sin cambios. Es una optimización comprobada, pero no medí ahorro monetario. Recuperarse tampoco borra el presupuesto consumido; un solo contenedor no acredita alta disponibilidad.

## Lámina 6 — Qué valor de negocio espero

**04:10–04:35**
El business case de Fase I plantea veinticuatro asesores y tres mil seiscientos clientes. Su ROI esperado a tres años es doscientos noventa y ocho punto seis por ciento. [pausa] Son proyecciones, no beneficios realizados. La condición central es que el cliente conserve un peso con cuatro centavos por cada peso de corretaje.

**04:35–05:00**
Las comisiones no justifican rotación innecesaria. El uno por ciento de compra y de venta es un supuesto académico, no una tarifa BBVA verificada. [pausa] Simulé ciento cincuenta clientes con superhéroes y villanos, de cinco a veinte millones de pesos, para darles personalidad sin usar datos reales. Siempre debe preservarse el perfil.

## Lámina 7 — Qué falta para producción

**05:00–05:25**
La autorización de producción permanece desactivada. El corpus tiene licencia no comercial, y necesito resolver derechos antes de otro uso. [pausa] También faltan evaluación prospectiva en español, secretos administrados, observabilidad durable y pruebas de carga sostenidas. No atribuyo al prototipo capacidades que aún no probé.

**05:25–05:50**
Para mí, MLOps conecta calidad con operación y GitOps hace revisables los cambios. [pausa] Reforcé la entrega con bitácora, versiones, capturas reales y diez referencias por documento. Los reportes tienen ocho a nueve páginas de contenido. Desde la portada se llega a documentos editables, pruebas y evidencias: cada afirmación debe poder comprobarse.

## Lámina 8 — Cuál es el siguiente paso

**05:50–06:15**
Propongo el piloto de nueve meses con seis asesores previsto en Fase I. En sombra, sin órdenes automáticas, compararía tiempo de preparación y utilidad de las señales contra una línea base. [pausa] El presupuesto previsto es nueve millones ochenta y tres mil cuatrocientos cuarenta y ocho pesos. La arquitectura funcionando no materializa por sí sola el ROI.

**06:15–06:40**
Mi conclusión es que ahora puedo explicar qué versión opero, cómo la valido y cómo respondo cuando falla. [pausa] El siguiente paso debe aportar evidencia de valor para el cliente y de costo operativo. Mantengo el ánimo de llevarlo a un piloto responsable, con una regla: la IA no sustituye el criterio del banquero; lo aumenta.

## Notas para ensayar — no leer en cámara

- Conserva las ocho láminas y cambia cada 50 segundos; el texto está organizado en dos bloques por lámina. Los tiempos son orientativos, no duración de audio medida.
- Ensaya con cronómetro. Si superas siete minutos, reduce pausas entre secciones; no aceleres cifras ni elimines las salvedades.
- En la lámina 3 puedes mostrar brevemente la [ejecución final aprobada](https://github.com/eduardoaburtoa/fase3-mlops-gitops-portafolios/actions/runs/46205957821).
- El [cierre de revisión](../evidencias/cierre_revision.md) contiene el antes y después y las seis solicitudes de cambios. Los PDF tienen 10, 11 y 10 páginas totales, incluyendo portada y declaración de IA.
- La comparación de latencia corresponde al ensayo original documentado, no a una nueva medición de esta edición del guion.
- No digas que el video personal ya está entregado: este texto prepara esa grabación.
