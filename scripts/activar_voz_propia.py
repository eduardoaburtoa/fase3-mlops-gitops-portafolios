#!/usr/bin/env python3
"""Activa un MP4 confirmado por el autor; prepara cambios antes de publicarlos.

Requiere ffprobe, ffmpeg, LibreOffice (soffice) y pdftotext en PATH.
No infiere identidad a partir de los codecs. No hace commit ni publica Google Docs.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
AUTHOR = 'Voz y presentación del autor'
FILES = ['README.md', 'VALIDACION_RUBRICA.md', 'CHANGELOG.md',
         'documentos/01_Pipeline.md', 'documentos/02_Operacion.md', 'documentos/03_Portfolio.md',
         'documentos/README.md', 'video/COMO_GRABAR.md', 'video/Guion_entrevista.md',
         'evidencias/bitacora.md', 'evidencias/cierre_revision.md']
DECLARATION = ('ChatGPT/Codex apoyó programación, pruebas, documentación, revisión visual y '
               'preparación de material de apoyo. La voz y la exposición del video son del autor; '
               'la asistencia de IA en guion y maquetación se conserva declarada.')
# Sólo afirmaciones sobre la narración; no confundir datos ficticios con voz generada.
PATTERN = re.compile(r'sint[eé]tic[oa]s?|synthetic|dramatiza(?:ci[oó]n|d[oa]s?)|'
                     r'(?:grabaci[oó]n|voz)\s+(?:con voz propia\s+|personal\s+|propia\s+)?pendiente', re.I)
SKIP = {'.git', '.venv', 'venv', '__pycache__', '.pytest_cache', 'runtime', 'node_modules'}
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'



def executable(name):
    found = shutil.which(name)
    if found: return found
    runtime = Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies'
    candidates = {
        'soffice': [Path('/Applications/LibreOffice.app/Contents/MacOS/soffice'), runtime / 'bin/override/soffice'],
        'pdftotext': [runtime / 'native/poppler/poppler/bin/pdftotext'],
        'ffmpeg': [Path('/opt/homebrew/bin/ffmpeg')],
        'ffprobe': [Path('/opt/homebrew/bin/ffprobe')],
    }
    for path in candidates.get(name, []):
        if path.is_file() and os.access(path, os.X_OK): return str(path)
    return None


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''): h.update(chunk)
    return h.hexdigest()


def probe(path):
    data = json.loads(subprocess.check_output([executable('ffprobe') or 'ffprobe', '-v', 'error', '-show_streams',
                                               '-show_format', '-of', 'json', str(path)], text=True))
    streams = data.get('streams', [])
    if not any(s.get('codec_type') == 'video' and not s.get('disposition', {}).get('attached_pic') for s in streams):
        raise ValueError('El archivo no tiene una pista de video real.')
    if not any(s.get('codec_type') == 'audio' for s in streams):
        raise ValueError('El archivo no tiene audio.')
    duration = float(data['format']['duration'])
    if not math.isfinite(duration) or duration <= 0: raise ValueError('Duración inválida.')
    if not {'mp4', 'mov'} & set(data['format']['format_name'].split(',')):
        raise ValueError('Se requiere un contenedor MP4 compatible.')
    subprocess.run([executable('ffmpeg') or 'ffmpeg', '-v', 'error', '-xerror', '-i', str(path),
                    '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return duration, streams


def rewrite(text, duration):
    seconds = f'{duration:.3f}'
    replacements = {
        'Material preparado; **grabación con voz propia pendiente**. Se conserva el MP4 sintético identificado':
            'Presentación con voz propia entregada; duración medida y archivo verificado',
        'La entrevista usa narración sintética y un guion dramatizado en primera persona. No reproduce la voz real del autor.':
            'La entrevista contiene la voz y la exposición del autor, con material de apoyo elaborado con asistencia de IA.',
        'Dramatización con narración sintética; la defensa personal del alumno es independiente':
            'Grabación personal entregada; la evaluación del dominio corresponde al docente',
        'La calificación y la aceptación de una entrevista dramatizada corresponden al docente; la grabación personal solicitada está pendiente y no se considera acreditada por el video sintético.':
            'La calificación y la evaluación de la presentación personal corresponden al docente; la grabación del autor está entregada.',
        'La voz personal sigue pendiente; conservé el video sintético identificado.':
            'En esa revisión la grabación personal seguía pendiente; conservé el ensayo previo como respaldo histórico.',
        'más una entrevista MP4 con narración sintética.':
            'más un ensayo MP4 previo a la grabación personal, hoy conservado como respaldo histórico.',
        'Video sintético identificado; grabación propia pendiente':
            'Grabación del autor entregada; duración real en video_validacion.json',
        'Guion, MP4 existente y material de grabación personal':
            'Guion, MP4 del autor y material de apoyo',
        'Es una dramatización con voces sintéticas y guion en primera persona, no una grabación de mi voz ni una entrevista real. El guion permite preparar una defensa personal y responder preguntas técnicas o de gestión.':
            'Es una simulación académica de entrevista presentada con mi propia voz. El guion apoya la exposición de decisiones técnicas y de gestión; no implica una entrevista laboral real.',
        'La entrevista es una dramatización de aproximadamente cinco minutos con narración sintética.':
            f'La entrevista contiene la voz del autor y dura {seconds} segundos, medidos sobre el MP4 entregado.',
        'La grabación personal aún está pendiente.': 'La grabación personal está entregada.',
        'Voces sintéticas del sistema. No reproduce la voz real del autor.':
            'Grabación con voz del autor. El guion es material de apoyo para la simulación académica.',
        '**Eduardo — guion dramatizado:**': '**Eduardo — guion de apoyo:**',
        'Esta presentación es una simulación de entrevista con voces sintéticas y reúne resultados reales de ejecución en un laboratorio académico.':
            'Esta presentación es una simulación de entrevista con mi propia voz y reúne resultados reales de ejecución en un laboratorio académico.',
        'El video sintético publicado permanece identificado hasta recibir y verificar el MP4 personal.':
            'El MP4 personal ya fue incorporado; su duración real se consulta en video_validacion.json.',
        'No declarar voz del autor mientras el MP4 sea sintético':
            'Se mantuvo la atribución del ensayo previo hasta disponer de la grabación personal',
        'Eduardo debe grabar su defensa con voz propia. El MP4 sintético se conserva, identificado como tal, hasta recibir y validar la nueva grabación. La revisión documental no cierra ese requisito ni garantiza una calificación.':
            'Eduardo entregó su defensa con voz propia. El ensayo anterior se conserva como respaldo para reversión. La calificación depende de la evaluación del docente.',
        '## Pendiente del autor': '## Presentación del autor',
        'El MP4 publicado sigue usando narración sintética hasta recibir y verificar la grabación de Eduardo.':
            'La voz y la exposición del MP4 son del autor; la asistencia de IA se limita al material de apoyo.',
        'Tras recibir y revisar la grabación, se reemplazará el MP4, se actualizará video_validacion.json y se retirarán las declaraciones de narración sintética de la documentación vigente. Mientras tanto, esas declaraciones permanecen y la autenticidad de una defensa personal sigue pendiente.':
            'La grabación personal ya fue incorporada y su validación está registrada. El ensayo anterior se conserva como respaldo; cualquier nueva sustitución requiere revisar de nuevo el contenido y su autoría.',
        'No digas que el video personal ya está entregado: este texto prepara esa grabación.':
            'La grabación personal está entregada; este texto permanece como guion de apoyo.',
        'La grabación personal solicitada está pendiente': 'La grabación personal está entregada',
        '299 segundos': f'{seconds} segundos',
        'Video MP4 de 5 minutos': 'Video MP4 con voz propia',
        'MP4 de 5 minutos': 'MP4 con voz propia',
    }
    for old, new in replacements.items(): text = text.replace(old, new)
    return text


def docx_text(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return '\n'.join(
            ''.join(n.text or '' for n in p.iter(W + 't'))
            for name in z.namelist() if name.startswith('word/') and name.endswith('.xml')
            for p in ET.fromstring(z.read(name)).iter(W + 'p'))


def rewrite_docx(data, duration):
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            blob = src.read(item.filename)
            if item.filename.startswith('word/') and item.filename.endswith('.xml'):
                root = ET.fromstring(blob); changed = False
                for p in root.iter(W + 'p'):
                    nodes = list(p.iter(W + 't')); old = ''.join(n.text or '' for n in nodes)
                    new = rewrite(old, duration)
                    if old.startswith('ChatGPT/Codex apoyó'): new = DECLARATION
                    if old != new and nodes:
                        # Only replace affected paragraphs; keep paragraph/cell/run properties.
                        nodes[0].text = new
                        for n in nodes[1:]: n.text = ''
                        changed = True
                if changed: blob = ET.tostring(root, encoding='utf-8', xml_declaration=True)
            dst.writestr(item, blob)
    return out.getvalue()


def unresolved(root, overrides=None):
    overrides = overrides or {}; found = []
    for p in sorted(root.rglob('*')):
        if not p.is_file() or any(part in SKIP for part in p.relative_to(root).parts): continue
        rel = p.relative_to(root).as_posix()
        if p.suffix.lower() in {'.md', '.txt', '.json', '.html', '.yml', '.yaml'}:
            try: text = overrides.get(rel, p.read_bytes()).decode('utf-8')
            except UnicodeDecodeError: continue
        elif p.suffix.lower() == '.docx': text = docx_text(overrides.get(rel, p.read_bytes()))
        elif p.suffix.lower() == '.pdf':
            if not executable('pdftotext'):
                found.append(f'{rel}: no se pudo inspeccionar PDF; instala pdftotext'); continue
            with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
                f.write(overrides.get(rel, p.read_bytes())); f.flush()
                text = subprocess.check_output([executable('pdftotext'), f.name, '-'], text=True)
        else: continue  # Code contains migration patterns; MP4 backup is intentionally historical.
        for number, line in enumerate(text.splitlines(), 1):
            if PATTERN.search(line): found.append(f'{rel}:{number}: {line.strip()}')
    return found


def commit_files(root, changes):
    """Per-file atomic replacement with rollback on handled errors; no implicit git writes."""
    originals = {rel: (root / rel).read_bytes() if (root / rel).exists() else None for rel in changes}
    touched = []
    try:
        for rel, data in changes.items():
            if originals[rel] == data: continue
            dest = root / rel; dest.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as f:
                f.write(data); tmp = Path(f.name)
            os.replace(tmp, dest); touched.append(rel)
    except Exception:
        for rel in reversed(touched):
            if originals[rel] is None: (root / rel).unlink(missing_ok=True)
            else: (root / rel).write_bytes(originals[rel])
        raise
    return touched


def activate(source, root, confirmed):
    if not confirmed: raise ValueError('Confirma autoría con --confirmar-voz-propia después de escuchar el MP4.')
    current = json.loads((root / 'evidencias/video_validacion.json').read_text())
    if current.get('interviewer', {}).get('ai_generated'):
        raise ValueError('La entrega incluye preguntas e intro con IA. Este activador de voz exclusiva no aplica; conserva la declaración mixta y prepara una revisión audiovisual.')
    source = source.resolve(); target = root / 'video/Entrevista_FaseIII.mp4'
    backup = root / 'video/_ensayo_sintetico.mp4'
    if source == backup.resolve(): raise ValueError('El respaldo del ensayo no puede activarse como voz propia.')
    duration, streams = probe(source)
    state = json.loads((root / 'evidencias/video_validacion.json').read_text())
    if state.get('narration') == AUTHOR and target.exists() and digest(source) == digest(target):
        remaining = unresolved(root)
        print('Archivos tocados: ninguno (ya estaba activado).')
        print('Menciones no resueltas:', json.dumps(remaining, ensure_ascii=False, indent=2))
        return 2 if remaining else 0
    for tool in ['soffice', 'pdftotext']:
        if not executable(tool): raise ValueError(f'Falta {tool}; no se modificó ningún archivo.')
    missing = [rel for rel in FILES if not (root / rel).is_file()]
    if missing: raise ValueError(f'Faltan documentos obligatorios: {missing}')
    changes = {rel: rewrite((root / rel).read_text(), duration).encode() for rel in FILES}
    declaration = json.loads((root / 'documentos/declaracion_ia.json').read_text())
    declaration['ChatGPT / OpenAI']['descripcion'] = DECLARATION
    changes['documentos/declaracion_ia.json'] = (json.dumps(declaration, ensure_ascii=False, indent=2) + '\n').encode()
    # Markdown originals share the declaration via JSON; include a readable row after activation.
    for rel in FILES[3:6]:
        text = changes[rel].decode()
        if '### Declaración de IA del video' not in text:
            text += '\n\n### Declaración de IA del video\n\n| Herramienta | Uso | Alcance |\n|---|---|---|\n| ChatGPT / OpenAI | Sí | ' + DECLARATION + ' |\n'
        changes[rel] = text.encode()
    with tempfile.TemporaryDirectory(prefix='vertice-video-') as tmp:
        tmp = Path(tmp); output = tmp / 'pdf'; output.mkdir()
        for stem in ['01_Pipeline', '02_Operacion', '03_Portfolio']:
            rel = f'documentos/{stem}.docx'
            changes[rel] = rewrite_docx((root / rel).read_bytes(), duration)
            staged = tmp / f'{stem}.docx'; staged.write_bytes(changes[rel])
            subprocess.run([executable('soffice'), f'-env:UserInstallation={(tmp / "profile").as_uri()}', '--headless',
                            '--convert-to', 'pdf', '--outdir', str(output), str(staged)], check=True,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            pdf = output / f'{stem}.pdf'
            if not pdf.exists(): raise ValueError('LibreOffice no generó el PDF; se conserva la entrega actual.')
            changes[f'documentos/{stem}.pdf'] = pdf.read_bytes()
    metadata = {'duration_seconds': duration, 'size_bytes': source.stat().st_size,
                'narration': AUTHOR, 'author_confirmed': True, 'sha256': digest(source),
                'streams': [{k: s[k] for k in ['codec_type', 'codec_name', 'width', 'height'] if k in s} for s in streams],
                'decode_errors': 0}
    changes['evidencias/video_validacion.json'] = (json.dumps(metadata, ensure_ascii=False, indent=2) + '\n').encode()
    remaining = unresolved(root, changes)
    print('Menciones no resueltas:', json.dumps(remaining, ensure_ascii=False, indent=2))
    if remaining:
        print('Archivos tocados: ninguno. Revisa las menciones antes de activar.'); return 2
    if not backup.exists():
        if not target.exists(): raise ValueError('No existe el video anterior para conservar respaldo.')
        if state.get('narration') == AUTHOR: raise ValueError('Falta el respaldo histórico; no se sobrescribe con otro video personal.')
        changes['video/_ensayo_sintetico.mp4'] = target.read_bytes()
    changes['video/Entrevista_FaseIII.mp4'] = source.read_bytes()
    touched = commit_files(root, changes)
    print('Archivos tocados:', json.dumps(touched, ensure_ascii=False, indent=2))
    print(f'Duración real: {duration:.3f} segundos.')
    if not 300 <= duration <= 420: print('AVISO: duración fuera de la pauta de 5–7 minutos; revisa la aceptación académica.')
    print('Revisión manual pendiente: abrir PDF/Word, revisar paginación y actualizar los tres Google Docs. No se publicaron cambios remotos.')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mp4', type=Path)
    parser.add_argument('--confirmar-voz-propia', action='store_true', help='Confirmo que revisé la grabación y la voz es del autor.')
    args = parser.parse_args()
    try: return activate(args.mp4, ROOT, args.confirmar_voz_propia)
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
        print(f'ERROR: {exc}'); print('No se completó la activación.'); return 1

if __name__ == '__main__': raise SystemExit(main())
