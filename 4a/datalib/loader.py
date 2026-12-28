#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 22:04:38 2026

@author: francescaroles
"""

"""Càrrega de fitxers CSV."""
import csv
from pathlib import Path
from typing import Dict, List, Union


def load_csv(filepath: Union[str, Path]) -> List[Dict[str, str]]:
    """Carrega un CSV i retorna una llista de diccionaris (una per fila).

    Args:
        filepath: Ruta del fitxer CSV.

    Returns:
        Llista de diccionaris amb les capçaleres com a claus.

    Raises:
        FileNotFoundError: Si el fitxer no existeix.
        ValueError: Si el fitxer és buit o no té capçalera.
    """
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"No s'ha trobat el fitxer: {path}")

    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"El fitxer CSV és buit: {path}")
        return [dict(row) for row in reader]