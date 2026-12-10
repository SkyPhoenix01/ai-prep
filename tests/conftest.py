"""Helper condivisi per i test degli esercizi.

I file degli esercizi stanno in cartelle come set1_python/G1/ che non sono
pacchetti Python: li carichiamo direttamente dal percorso.
"""
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def carica(percorso_relativo: str):
    """Importa un modulo dato il percorso relativo alla radice della repo.

    Se il file non esiste il test viene saltato (esercizio non ancora fatto),
    cosi' i giorni futuri non risultano "falliti".
    """
    percorso = ROOT / percorso_relativo
    if not percorso.exists():
        pytest.skip(f"File non ancora presente: {percorso_relativo}")
    nome = "esercizio_" + percorso_relativo.replace("/", "_").replace(".py", "")
    spec = importlib.util.spec_from_file_location(nome, percorso)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    # la cartella dell'esercizio va nel path, cosi' funzionano gli import locali
    sys.path.insert(0, str(percorso.parent))
    try:
        spec.loader.exec_module(modulo)
    finally:
        sys.path.remove(str(percorso.parent))
    return modulo
