# Producción y validación de la entrevista final

La versión publicada dura **7:35 (454.659 segundos)**, en Full HD 1920×1080, H.264 y AAC. Conserva mis 8 respuestas grabadas, el diseño blanco, las gráficas animadas y la música instrumental original. Cada respuesta está precedida por una pregunta con voz femenina en español de México.

Las respuestas están grabadas con la voz de Eduardo Aburto. Las 8 preguntas usan una voz femenina generada con IA y la introducción visual procede del clip de Gemini. Es una simulación académica de entrevista, no una entrevista laboral real.

[Ver entrevista](Entrevista_FaseIII.mp4) · [Guion final](Guion_entrevista.md) · [Validación y SHA-256](../evidencias/video_validacion.json)

## Comprobación del archivo

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height -of json video/Entrevista_FaseIII.mp4
ffmpeg -v error -xerror -i video/Entrevista_FaseIII.mp4 -f null -
python -m pytest pruebas -q
```

La duración medida incluye la intro, 8 preguntas y 8 respuestas. La pauta anterior de 5–7 minutos era orientativa; la versión final aprobada por el autor dura 7:35. Los codecs no demuestran identidad: las respuestas proceden de los 8 audios proporcionados por Eduardo. Las preguntas se generaron con la voz es-MX-DaliaNeural; el clip de apertura se atribuye a Gemini y no se presenta como una filmación real.

## Sustitución y mantenimiento

El MP4 reemplaza la versión anterior en la misma ruta, por lo que los enlaces existentes siguen funcionando. Se retiró el teleprompter por petición del autor. Git conserva versiones anteriores en su historial; no se incluye un segundo MP4 de ensayo en la entrega actual.

El activador `scripts/activar_voz_propia.py` corresponde al flujo anterior de narración exclusivamente personal. No se utiliza para esta entrevista de autoría mixta; rechaza su activación para evitar borrar las atribuciones de IA. Cualquier nueva edición debe actualizar duración, hash, guion y declaraciones, mantener las atribuciones y pasar las pruebas antes de publicarse.
