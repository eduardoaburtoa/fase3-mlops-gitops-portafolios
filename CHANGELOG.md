# Bitácora de Fase III

## 2 de diciembre de 2026 · Revisión de la entrega publicada

- Reejecuté las 25 pruebas: todas aprobadas. Las cinco vistas de Streamlit no reportaron excepciones.
- Comprobé los enlaces locales de Markdown: ninguno roto. Los SHA-256 de los tres PDF y del video coinciden con sus evidencias; las extensiones son 10, 11 y 11 páginas.
- Actualicé el recuento de pruebas y la referencia de Actions en la matriz de cobertura; añadí el acceso de Drive al índice documental y al guion.
- Aclaré el contexto histórico de las 9 pruebas mencionadas en la grabación, sin cambiar las respuestas del autor ni el video.
- Conservé el contenido de los tres informes, el modelo y el umbral 0.20. Persiste un aviso de deprecación de httpx/Starlette en el entorno local; no impide las pruebas.

## 29 de noviembre de 2026 · Paridad Markdown y PDF

- Causa: la sección final se añadió a Markdown, pero los Word se modificaron por una ruta independiente y los PDF se exportaron desde esos Word. No fue un límite de página de LibreOffice. El exportador local anterior tampoco estaba versionado ni reconocía `###` como encabezado.
- Restituí `scripts/build_reports.py`, con plantilla versionada y dependencias documentadas, para regenerar los tres Word y PDF directamente desde sus Markdown finales.
- Añadí pruebas que abren cada PDF, comprueban todos los encabezados `##`/`###`, la declaración completa de autoría y la fila Gemini en Sí. Actions valida tanto los PDF publicados como una regeneración limpia sin Word/PDF previos.
- Renombré `chapters` a `secciones_logicas`: son 8 pares de pregunta y respuesta, no capítulos del contenedor. Los bytes y SHA-256 del video se conservan.

## 29 de noviembre de 2026 · Entrevista final publicada

- Reemplacé el MP4 anterior por la entrevista de 7:35 con mis 8 respuestas grabadas, 8 preguntas con voz femenina generada con IA e intro visual de Gemini.
- Conservé el fondo blanco, las gráficas animadas y la música; retiré el teleprompter y sus enlaces.
- Actualicé el guion, la validación de duración y SHA-256, y las declaraciones de autoría en los documentos.

## 1.1.2 · 28 de noviembre de 2026

- Preparé el activador coordinado del video, con respaldo, medición real y candado de consistencia; no lo ejecuté sobre la entrega.
- Añadí navegación interna de nueve destinos al README.
- Conservé las declaraciones vigentes y los PDF/Word actuales hasta activar una grabación personal verificada.
- Verifiqué de nuevo los tres Google Docs en incógnito. Los PDF mantienen 10, 11 y 10 páginas; sus tablas de cobertura están en las páginas 10, 11 y 10, respectivamente.

## 1.1.1 · 28 de noviembre de 2026

- Actualicé el teleprompter con la trayectoria completa, las seis ramas integradas y la ejecución final aprobada.
- Incorporé interpretación de errores, la meta de recall no alcanzada, trazabilidad local, optimización comprobada y límites del piloto. Conservé ocho láminas y objetivo de 6:40, sujeto a ensayo personal.

## 1.1.0 · 28 de noviembre de 2026

- Amplié los tres documentos con datos, auditoría, optimización, stack y valor esperado del negocio.
- Incorporé bitácora y procedencia por commits, capturas reales de Actions y Docker, y diez referencias por documento.
- Regeneré PDF y Word con revisión visual; actualicé los tres Google Docs y comprobé su lectura en incógnito.
- Preparé teleprompter de 6:40, ocho láminas y guía de grabación. En esa revisión la grabación personal seguía pendiente; la entrega actual lo reemplaza con las respuestas grabadas de Eduardo.
- Conservé modelo, umbral 0.20, pruebas y configuración de ingeniería. Las mejoras se organizaron en seis ramas secuenciales con PR y validación antes de fusionar.

## 1.0.0 · 26 de noviembre de 2026

- Conservé el modelo y umbral de Actividad 6 y documenté los commits de continuidad.
- Integré validación de integridad, contratos de API y reglas de negocio.
- Registré una reevaluación real en MLflow y comprobé recarga idéntica.
- Construí y ejecuté Docker localmente; probé deriva de estado, candidato no listo y retardo de 400 ms con rollback.
- Publiqué CI y CD académico: primera corrida completa 45922494111 aprobada en GitHub Actions.
- Corregí la comprobación de autenticación en la reconciliación y el registro de excepciones del middleware.
- Validé las cinco vistas de Streamlit y produje documentos PDF, Word y Google Docs, más un ensayo MP4 previo a la grabación personal, posteriormente reemplazado en la entrega.

### Iteraciones y límites

La primera invocación local del experimento se adelantó al final de la construcción de la imagen y falló sin desplegar; se repitió después de completar el build. El primer registro MLflow no incluía firma; se agregó un ejemplo NumPy y firma explícita tras detectar una incompatibilidad de inferencia con una lista convertida a tabla. La reevaluación final pasó sin esa advertencia. Las pruebas emitieron una advertencia de deprecación de httpx en Starlette; no produjo fallos, pero queda como mantenimiento del entorno.

El despliegue de Actions termina con su ejecutor. No existe un servicio de producción persistente ni una validación prospectiva de rentabilidad. La autorización de producción permanece desactivada.
