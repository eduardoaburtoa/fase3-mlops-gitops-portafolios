# Matriz de cobertura de Fase III

[Portada](README.md) · [Documentos](documentos/README.md)

| Criterio de la rúbrica | Implementación | Evidencia | Límite explícito |
|---|---|---|---|
| Pipeline automatizado de IA, 25 % | GitHub Actions valida datos, código, modelo y despliega Docker mediante estado declarativo | pipeline.yml, hashes, MLflow, corrida 45922494111 aprobada, dos ejecuciones locales | CD en ejecutor temporal; no hosting permanente ni servicio bancario |
| Documento técnico de operación, 25 % | API, métricas, correlación, presupuestos, rollback y optimización por idempotencia | 02_Operacion.pdf, auditoria.jsonl, despliegue.json y revisión final | Contadores en memoria, una instancia, no trazas distribuidas |
| Portfolio técnico estratégico, 25 % | Contexto, valor potencial, stack, trayectoria, resultados, gobernanza y siguiente piloto | 03_Portfolio.pdf, arquitectura, gráfica y captura de Streamlit | No se afirma ahorro ni rentabilidad real medida |
| Entrevista profesional, 25 % | Ocho preguntas y respuestas sobre negocio, arquitectura, resultados, recuperación y gobierno | Entrevista_FaseIII.mp4, 299 segundos, guion y validación de decodificación | Dramatización con narración sintética; la defensa personal del alumno es independiente |

## Comprobaciones efectuadas

- Nueve pruebas automatizadas locales aprobadas.
- Cinco vistas de Streamlit ejecutadas sin excepciones.
- Predicciones de 452 registros coincidentes con la evidencia congelada.
- Recarga de modelo desde MLflow con probabilidades idénticas.
- Dos incidentes Docker y recuperación del estado declarativo, repetidos en revisión final.
- Documentos PDF y Word revisados visualmente y convertidos a Google Docs.
- Video MP4 con imagen y audio, ocho escenas y decodificación sin errores.

Esta matriz documenta cobertura y evidencias. La calificación y la aceptación de una entrevista dramatizada corresponden al docente; la grabación personal solicitada está pendiente y no se considera acreditada por el video sintético.

## Revisión editorial · 28 de noviembre de 2026

Los PDF finales contienen 10, 11 y 10 páginas, respectivamente: 8, 9 y 8 de contenido, excluyendo portada y declaración de IA. Se verificaron visualmente tablas y figuras. Cada documento incluye diez referencias, conclusiones propias y cobertura de los cuatro apartados. El portfolio incorpora el stack y las proyecciones de Fase I, identificadas como expectativas, no resultados financieros observados.

Los tres Google Docs se actualizaron en el mismo enlace y se abrieron sin cuenta en una ventana de incógnito. Se incorporaron bitácora, registro de versiones, capturas reales de Actions y Docker, y material para la grabación personal. [Comparación y ramas](evidencias/cierre_revision.md).
