#!/usr/bin/env python3
"""Genera los tres informes Word/PDF desde Markdown y la plantilla versionada.

Requiere requirements-docs.txt y LibreOffice. No modifica Markdown, video ni modelo.
La plantilla contiene sólo portada, declaración y estilos, nunca el cuerpo del informe.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata
from urllib.parse import urljoin

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
STEMS = ('01_Pipeline', '02_Operacion', '03_Portfolio')
REPO = 'https://github.com/eduardoaburtoa/fase3-mlops-gitops-portafolios/blob/main/documentos/'
PHRASES = ('voz femenina', 'simulación académica', 'Gemini')


def plain(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    return text.replace('**', '').replace('`', '').replace('*', '')


def normalized(text):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', plain(text))).casefold()


def inline(paragraph, text):
    for part in re.split(r'(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*|`[^`]+`|\*[^*]+\*)', text):
        link = re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)', part)
        if link:
            label, url = link.groups()
            url = urljoin(REPO, url)
            element = OxmlElement('w:hyperlink')
            element.set(qn('r:id'), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
            run = OxmlElement('w:r'); props = OxmlElement('w:rPr')
            color = OxmlElement('w:color'); color.set(qn('w:val'), '004481'); props.append(color)
            run.append(props); node = OxmlElement('w:t'); node.text = label; run.append(node)
            element.append(run); paragraph._p.append(element)
        else:
            run = paragraph.add_run(plain(part))
            if part.startswith('**'): run.bold = True
            elif part.startswith('*'): run.italic = True
            if part.startswith('`'): run.font.name = 'Courier New'; run.font.size = Pt(10)


def table(doc, rows, keep_together=False):
    count = len(rows[0])
    if any(len(row) != count for row in rows):
        raise ValueError('Tabla Markdown con distinto número de celdas por fila.')
    widths = {2: [2, 4.5], 3: [1.6, 2.2, 2.7], 4: [.8, 1.1, 2.3, 2.3],
              5: [1.3, .4, 1.3, 1.4, 2.1]}.get(count, [6.5 / count] * count)
    result = doc.add_table(rows=0, cols=count); result.autofit = False
    for col, width in zip(result.columns, widths): col.width = Inches(width)
    for index, row in enumerate(rows):
        target = result.add_row()
        target._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        if index == 0: target._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        for cell, text, width in zip(target.cells, row, widths):
            cell.width = Inches(width); p = cell.paragraphs[0]; inline(p, text)
            p.paragraph_format.space_after = Pt(5); p.paragraph_format.space_before = Pt(5)
            p.paragraph_format.line_spacing = 1.05
            p.paragraph_format.keep_with_next = keep_together
            for run in p.runs:
                run.font.size = Pt(10); run.bold = index == 0
                run.font.color.rgb = RGBColor.from_string('FFFFFF' if index == 0 else '172B4D')
            props = cell._tc.get_or_add_tcPr(); shade = OxmlElement('w:shd')
            shade.set(qn('w:fill'), '004481' if index == 0 else ('EFF5FA' if index % 2 else 'FFFFFF'))
            props.append(shade); borders = OxmlElement('w:tcBorders')
            for edge in ('top', 'left', 'bottom', 'right'):
                line = OxmlElement('w:' + edge)
                for k, v in [('val', 'single'), ('sz', '4'), ('color', 'D9D9D9')]: line.set(qn('w:' + k), v)
                borders.append(line)
            props.append(borders)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.keep_with_next = keep_together


def build_docx(md, output):
    doc = Document(ROOT / 'documentos/Plantilla.docx')
    source = md.read_text(encoding='utf-8'); lines = source.splitlines()
    if not lines or not lines[0].startswith('# '): raise ValueError(f'Falta título: {md}')
    title = lines[0][2:]
    title_slot = next(p for p in doc.paragraphs if p.text == '{{TITULO}}')
    title_slot.text = title
    declaration = json.loads((ROOT / 'documentos/declaracion_ia.json').read_text())
    for row in doc.tables[1].rows[1:]:
        name = row.cells[0].text.strip()
        values = declaration[name]
        row.cells[1].text = values['uso']; row.cells[2].text = values['descripcion']
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.line_spacing = 1
                for run in p.runs: run.font.size = Pt(10)
    doc.styles['Normal'].font.size = Pt(11)
    doc.styles['Normal'].paragraph_format.line_spacing = 1.15
    for style in ('Heading 1', 'Heading 2', 'Heading 3'):
        doc.styles[style].font.color.rgb = RGBColor.from_string('004481')
    i = 1; references = False; in_code = False; closing_block = False
    while i < len(lines):
        line = lines[i].strip()
        # The identical author line is already on the cover; all actual content is retained.
        if not line or line == 'Eduardo Aburto Angulo · Fase III': i += 1; continue
        if line.startswith('```'): in_code = not in_code; i += 1; continue
        heading = re.fullmatch(r'(#{2,6})\s+(.+)', line)
        if heading and not in_code:
            references = heading[2] == 'Referencias'
            if heading[2] == 'Cobertura de la rúbrica': closing_block = True
            p = doc.add_heading(plain(heading[2]), len(heading[1]) - 1)
            p.paragraph_format.keep_with_next = True
            i += 1; continue
        if line.startswith('|') and not in_code:
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                row = [cell.strip() for cell in re.split(r'(?<!\\)\|', lines[i].strip().strip('|'))]
                if not all(re.fullmatch(r'[:\- ]+', cell) for cell in row): rows.append(row)
                i += 1
            table(doc, rows, closing_block); continue
        picture = re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)', line)
        if picture and not in_code:
            path = (md.parent / picture[2]).resolve()
            if not path.is_file() or not path.is_relative_to(ROOT): raise ValueError(f'Imagen inválida: {path}')
            p = doc.add_paragraph(); p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(str(path), width=Inches(6.2)); i += 1; continue
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = closing_block
        if in_code:
            run = p.add_run(line); run.font.name = 'Courier New'; run.font.size = Pt(9)
        else: inline(p, line)
        if references:
            p.paragraph_format.left_indent = Inches(.25)
            p.paragraph_format.first_line_indent = Inches(-.25)
            p.paragraph_format.space_after = Pt(2)
        if line.startswith('Figura '):
            for run in p.runs: run.italic = True; run.font.size = Pt(9)
        i += 1
    if in_code: raise ValueError('Bloque de código Markdown sin cierre.')
    doc.core_properties.title = title; doc.core_properties.author = 'Eduardo Aburto Angulo'
    fields = OxmlElement('w:updateFields'); fields.set(qn('w:val'), 'true'); doc.settings.element.append(fields)
    doc.save(output)


def soffice_path(explicit=None):
    if explicit: return explicit
    for name in ('soffice', 'libreoffice'):
        found = shutil.which(name)
        if found: return found
    for path in [Path('/Applications/LibreOffice.app/Contents/MacOS/soffice'),
                 Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/soffice']:
        if path.is_file(): return str(path)
    raise RuntimeError('Instala LibreOffice o indica --soffice /ruta/al/ejecutable.')


def audit(md, pdf):
    reader = PdfReader(pdf); pages = [p.extract_text() or '' for p in reader.pages]
    text = '\n'.join(pages); searchable = normalized(text)
    headings = re.findall(r'^#{2,3}\s+(.+)$', md.read_text(), re.M)
    missing = [h for h in headings if normalized(h) not in searchable]
    auth = 'Las respuestas están grabadas con la voz de Eduardo Aburto.'
    literal = {p: p in re.sub(r'\s+', ' ', text) for p in PHRASES}
    if missing or not all(literal.values()) or normalized(auth) not in searchable:
        raise ValueError(f'{pdf.name}: secciones faltantes={missing}; frases={literal}')
    return {'documento': pdf.name, 'paginas': len(pages), 'secciones_md': len(headings),
            'secciones_pdf': len(headings) - len(missing), 'encabezados': headings,
            'autoria_encontrada': True, 'frases_literales': literal,
            'pagina_cobertura': next(i + 1 for i, t in enumerate(pages) if 'Cobertura de la rúbrica' in t),
            'sha256_md': hashlib.sha256(md.read_bytes()).hexdigest(),
            'sha256_pdf': hashlib.sha256(pdf.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'documentos')
    parser.add_argument('--soffice', help='Ejecutable de LibreOffice; por defecto se busca en PATH.')
    args = parser.parse_args(); executable = soffice_path(args.soffice)
    destination = args.output_dir.resolve(); destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='vertice-reports-') as tmp:
        stage = Path(tmp); pdf_dir = stage / 'pdf'; pdf_dir.mkdir(); results = []
        for stem in STEMS:
            md = ROOT / 'documentos' / (stem + '.md')
            word = stage / (stem + '.docx'); build_docx(md, word)
            subprocess.run([executable, f'-env:UserInstallation={(stage / "lo-profile").as_uri()}',
                            '--headless', '--convert-to', 'pdf', '--outdir', str(pdf_dir), str(word)],
                           check=True, capture_output=True, text=True, timeout=180)
            pdf = pdf_dir / (stem + '.pdf')
            if not pdf.is_file(): raise RuntimeError(f'LibreOffice no generó {pdf.name}')
            results.append(audit(md, pdf))
        # Only publish after all three reports pass their extraction checks.
        for stem in STEMS:
            shutil.copy2(stage / (stem + '.docx'), destination / (stem + '.docx'))
            shutil.copy2(pdf_dir / (stem + '.pdf'), destination / (stem + '.pdf'))
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
