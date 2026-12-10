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

    Il test viene saltato (esercizio non ancora fatto), cosi' i giorni futuri
    non risultano "falliti", se:
    - il file non esiste, oppure
    - il file contiene ancora la riga `DA_FARE = True` (lo scheletro iniziale).
    Quando hai finito l'esercizio cancella quella riga.
    """
    percorso = ROOT / percorso_relativo
    if not percorso.exists():
        pytest.skip(f"File non ancora presente: {percorso_relativo}")
    if da_fare(percorso):
        pytest.skip(f"Esercizio ancora da fare (c'e' DA_FARE = True): {percorso_relativo}")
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


def da_fare(percorso: Path) -> bool:
    """True se il file e' ancora lo scheletro (contiene la riga DA_FARE = True)."""
    for riga in percorso.read_text(encoding="utf-8").splitlines():
        if riga.split("#")[0].strip().replace(" ", "") == "DA_FARE=True":
            return True
    return False
