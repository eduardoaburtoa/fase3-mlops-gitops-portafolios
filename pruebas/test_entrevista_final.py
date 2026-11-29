"""Vincula la entrega audiovisual con su declaración y evita enlaces retirados."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_video_publicado_coincide_con_validacion():
    state = json.loads((ROOT / 'evidencias/video_validacion.json').read_text())
    video = ROOT / 'video/Entrevista_FaseIII.mp4'
    assert hashlib.sha256(video.read_bytes()).hexdigest() == state['sha256']
    assert video.stat().st_size == state['size_bytes']
    assert state['decode_errors'] == 0
    assert state['interviewer']['ai_generated'] is True
    assert state['interviewer']['questions'] == state['answers']['count'] == 8
    assert state['answers']['ai_generated'] is False
    assert state['intro']['ai_generated'] is True
    assert 'entrevistadora generada con IA' in state['narration']


def test_autoria_mixta_declarada_y_teleprompter_retirado():
    declarations = json.loads((ROOT / 'documentos/declaracion_ia.json').read_text())
    assert declarations['Gemini (Google)']['uso'] == 'Sí'
    assert declarations['Microsoft Edge TTS']['uso'] == 'Sí'
    assert not (ROOT / 'video/Teleprompter.md').exists()
    assert not (ROOT / 'video/_ensayo_sintetico.mp4').exists()
    for relative in ['README.md', 'documentos/README.md', 'video/COMO_GRABAR.md']:
        text = (ROOT / relative).read_text()
        assert 'Teleprompter.md' not in text
        assert 'grabación personal aún está pendiente' not in text
    assert '8 preguntas' in (ROOT / 'README.md').read_text()
