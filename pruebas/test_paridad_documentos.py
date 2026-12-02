"""Comprueba entregables PDF reales contra Markdown, no sólo metadatos."""
import json
from pathlib import Path
import re
import unicodedata

from pypdf import PdfReader
import pytest

ROOT = Path(__file__).resolve().parents[1]
STEMS = ('01_Pipeline', '02_Operacion', '03_Portfolio')


def canon(text):
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', text)).casefold()


def pdf_text(stem):
    return '\n'.join(page.extract_text() or '' for page in PdfReader(ROOT / 'documentos' / f'{stem}.pdf').pages)


def missing_headings(markdown, exported):
    headings = re.findall(r'^#{2,3}\s+(.+)$', markdown, flags=re.M)
    return [h for h in headings if canon(h) not in canon(exported)]


def author_phrase(markdown):
    section = markdown.split('### Autoría de la entrevista final', 1)[1].strip()
    return section.split('\n\n', 1)[0]


@pytest.mark.parametrize('stem', STEMS)
def test_todas_las_secciones_markdown_estan_en_pdf(stem):
    markdown = (ROOT / 'documentos' / f'{stem}.md').read_text()
    assert not missing_headings(markdown, pdf_text(stem))


@pytest.mark.parametrize('stem', STEMS)
def test_autoria_completa_del_video_en_pdf(stem):
    state = json.loads((ROOT / 'evidencias/video_validacion.json').read_text())
    # Includes the current mixed authorship; does not rely on one exact narration label.
    declares_author = state.get('author_confirmed') is True or any(
        word in state.get('narration', '').casefold() for word in ('autor', 'eduardo'))
    if declares_author:
        markdown = (ROOT / 'documentos' / f'{stem}.md').read_text()
        text = pdf_text(stem)
        assert canon(author_phrase(markdown)) in canon(text), f'{stem}: falta la declaración completa'
        for literal in ('voz femenina', 'simulación académica', 'Gemini'):
            assert literal in re.sub(r'\s+', ' ', text), f'{stem}: falta {literal}'


@pytest.mark.parametrize('stem', STEMS)
def test_tabla_declaracion_gemini_en_si(stem):
    # Verify the exported table itself, not the JSON from which it was built.
    text = re.sub(r'\s+', ' ', pdf_text(stem))
    assert re.search(r'Gemini\s*\(Google\)\s+Sí\s+', text)


def test_candado_detecta_una_seccion_omitida():
    markdown = '## Arquitectura\n\nTexto\n\n### Autoría de la entrevista final\n\nDeclaración'
    assert missing_headings(markdown, 'Arquitectura\nTexto') == ['Autoría de la entrevista final']
    assert missing_headings(markdown, 'Arquitectura\nAutoría de la entrevista\nfinal') == []
