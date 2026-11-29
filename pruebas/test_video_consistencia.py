"""Candado documental; no activa ni sustituye el video publicado."""
import json
from pathlib import Path
from scripts.activar_voz_propia import AUTHOR, FILES, PATTERN, ROOT, rewrite, unresolved, commit_files


def test_narracion_coherente_con_repositorio():
    state = json.loads((ROOT / 'evidencias/video_validacion.json').read_text())
    if state.get('narration') == AUTHOR:
        assert state.get('author_confirmed') is True
        assert state['duration_seconds'] > 0
        assert not unresolved(ROOT), '\n'.join(unresolved(ROOT))


def test_reemplazos_contextuales_e_idempotentes():
    for rel in FILES:
        original = (ROOT / rel).read_text()
        updated = rewrite(original, 395.2)
        assert not PATTERN.search(updated), rel
        assert rewrite(updated, 395.2) == updated, rel
    assert 'histórico' in rewrite('más una entrevista MP4 con narración sintética.', 395.2)
    assert '67.11 %' in rewrite('precisión 67.11 %; umbral 0.20', 395.2)


def test_candado_detecta_mencion_fuera_de_lista(tmp_path):
    (tmp_path / 'otra_carpeta').mkdir()
    (tmp_path / 'otra_carpeta/nota.md').write_text('La entrevista usa narración sintética.')
    assert unresolved(tmp_path)
    (tmp_path / 'otra_carpeta/nota.md').write_text('Datos ficticios; voz del autor.')
    assert not unresolved(tmp_path)


def test_escritura_idempotente(tmp_path):
    changes = {'video/nota.md': b'Grabacion personal'}
    assert commit_files(tmp_path, changes) == ['video/nota.md']
    assert commit_files(tmp_path, changes) == []
