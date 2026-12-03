# Entrevista final

Las respuestas están grabadas con la voz de Eduardo Aburto. Las 8 preguntas usan una voz femenina generada con IA y la introducción visual procede del clip de Gemini. Es una simulación académica de entrevista, no una entrevista laboral real.

[Ver el video de 7:35 en Google Drive](https://drive.google.com/file/d/1usK69HJHARL4hdwNqO5ZKLk-a0NzFWYd/view) · [Archivo MP4](Entrevista_FaseIII.mp4) · [Validación](../evidencias/video_validacion.json)

> **Nota de actualización · 2 de diciembre de 2026:** conservo el guion de las respuestas grabadas. La mención de 9 pruebas corresponde a la etapa presentada en el video; la suite actual tiene 25 pruebas aprobadas, incluidas las verificaciones posteriores de autoría y paridad documental.

## 1. Qué problema resuelvo

**Entrevistadora — voz generada con IA:** Eduardo, para comenzar, cuéntanos quién eres y qué problema resuelve tu proyecto.

**Eduardo — respuesta grabada:**

Soy Eduardo Aburto Angulo, banquero patrimonial sénior, con 20 años en banca.  Mi proyecto es un asistente para preparar revisiones de portafolio. Quiero llegar a cada conversación con señales claras y argumentos que pueda explicar. La IA no sustituye el criterio del banquero; lo aumenta.


El problema es priorizar la revisión sin confundir una noticia con una orden.  El modelo identifica noticias financieras negativas en inglés. Esa señal inicia análisis; no autoriza comprar ni vender. Mi responsabilidad sigue siendo revisar el contexto, la idoneidad y el impacto neto para el cliente.

## 2. Cómo integré la solución

**Entrevistadora — voz generada con IA:** ¿Cómo integraste la solución y qué aprovechaste de las etapas anteriores?

**Eduardo — respuesta grabada:**

Conservé la SVM calibrada de Actividad 6 y el umbral 0.20.  FastAPI define contratos de entrada y salida; Docker empaqueta el servicio. MLflow registra el modelo y sus métricas. Streamlit facilita la lectura de resultados. Cada componente responde a una necesidad de operación verificable.


No empecé desde cero. Actividades 4 y 5 aportaron comparación y seguimiento; la 6, evaluación. Fase 2 integró la API y Docker; actividades 8 y 9 añadieron observabilidad y gobierno.  Documenté esa cadena por commits. En esta fase conservé el modelo y el umbral; no los reajusté con el test.

## 3. Qué ocurre con un cambio

**Entrevistadora — voz generada con IA:** Cuando haces un cambio, ¿cómo verificas que sea seguro antes de desplegarlo?

**Eduardo — respuesta grabada:**

La automatización verifica datos y código: hashes, etiquetas, identificadores, posiciones simuladas, autenticación y entradas inválidas.  Las 9 pruebas aprobaron. También comprobé que el modelo recargado desde MLflow conserva sus probabilidades. Git versiona el código y la configuración; el hash identifica el modelo. Si la validación falla, no hay despliegue.


Con la validación aprobada, construyo una imagen identificada por commit y verifico salud y versión.  Las 6 ramas de mejora se integraron después de sus pruebas; la ejecución final también aprobó validación y despliegue. Es un ejecutor temporal: acredita el proceso, no alojamiento permanente ni alta disponibilidad bancaria.

## 4. Qué resultados puedo defender

**Entrevistadora — voz generada con IA:** ¿Qué resultados puedes defender y cuáles son las limitaciones del modelo?

**Eduardo — respuesta grabada:**

Reevalué 452 noticias. La exactitud fue 92.26 %; el F1, 0.74, y el área bajo la curva, 0.95.  10 falsos negativos omitieron señales; 25 falsos positivos añadieron revisiones. Esos errores importan más que una cifra aislada.


El recall fue 83.61 % y la precisión, 67.11 %.  La meta histórica conjunta exigía recall de 90 %; no se alcanzó. Tampoco demostré rentabilidad en fondos mexicanos: una noticia negativa y la pérdida de un fondo son fenómenos distintos.

## 5. Cómo respondí a incidentes

**Entrevistadora — voz generada con IA:** ¿Cómo pusiste a prueba la respuesta a incidentes y qué ocurrió después de intervenir?

**Eduardo — respuesta grabada:**

Probé un candidato sin salud y un retardo de 400 milisegundos. El primero fue rechazado; el segundo activó rollback tras 2 ventanas fuera del objetivo.  Los logs correlacionan solicitudes y la auditoría registra despliegue, rechazo y recuperación. Es trazabilidad local, todavía sin almacenamiento inmutable ni trazas distribuidas.


El percentil 95 se recuperó de unos 426 a 6.6 milisegundos.  La reconciliación evita recrear un contenedor sano sin cambios. Es una optimización comprobada, pero no medí ahorro monetario. Recuperarse tampoco borra el presupuesto consumido; un solo contenedor no acredita alta disponibilidad.

## 6. Qué valor de negocio espero

**Entrevistadora — voz generada con IA:** Desde tu experiencia como banquero, ¿qué valor esperas para el cliente y para el negocio?

**Eduardo — respuesta grabada:**

El business case de Fase I plantea 24 asesores y 3,600 clientes. Su ROI esperado a 3 años es 298.6 %.  Son proyecciones, no beneficios realizados. La condición central es que el cliente conserve $1.04 por cada $1 de corretaje.


Las comisiones no justifican rotación innecesaria. El 1 % de compra y de venta es un supuesto académico, no una tarifa BBVA verificada.  Simulé 150 clientes con superhéroes y villanos, de 5 a 20 millones de pesos, para darles personalidad sin usar datos reales. Siempre debe preservarse el perfil.

## 7. Qué falta para producción

**Entrevistadora — voz generada con IA:** ¿Qué falta para llevar esta solución a producción de manera responsable?

**Eduardo — respuesta grabada:**

La autorización de producción permanece desactivada. El corpus tiene licencia no comercial, y necesito resolver derechos antes de otro uso.  También faltan evaluación prospectiva en español, secretos administrados, observabilidad durable y pruebas de carga sostenidas. No atribuyo al prototipo capacidades que aún no probé.


Para mí, MLOps conecta calidad con operación y GitOps hace revisables los cambios.  Reforcé la entrega con bitácora, versiones, capturas reales y 10 referencias por documento. Los reportes tienen 8 a 9 páginas de contenido. Desde la portada se llega a documentos editables, pruebas y evidencias: cada afirmación debe poder comprobarse.

## 8. Cuál es el siguiente paso

**Entrevistadora — voz generada con IA:** Para cerrar, ¿cuál sería el siguiente paso y con qué conclusión te quedas?

**Eduardo — respuesta grabada:**

Propongo el piloto de 9 meses con 6 asesores previsto en Fase I. En sombra, sin órdenes automáticas, compararía tiempo de preparación y utilidad de las señales contra una línea base.  El presupuesto previsto es $9,083,448 MXN. La arquitectura funcionando no materializa por sí sola el ROI.


Mi conclusión es que ahora puedo explicar qué versión opero, cómo la valido y cómo respondo cuando falla.  El siguiente paso debe aportar evidencia de valor para el cliente y de costo operativo. Mantengo el ánimo de llevarlo a un piloto responsable, con una regla: la IA no sustituye el criterio del banquero; lo aumenta.
