#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 22:06:14 2026

@author: francescaroles
"""

"""Funcions estadístiques sobre llistes de diccionaris."""
from typing import Dict, List


def _extract_values(data: List[Dict], key: str) -> List[float]:
    """Extreu els valors numèrics d'una clau, ignorant els buits.

    Raises:
        KeyError: Si la clau no existeix en alguna fila.
        ValueError: Si un valor no és numèric o no hi ha dades.
    """
    values = []
    for i, row in enumerate(data):
        if key not in row:
            raise KeyError(f"La clau '{key}' no existeix a la fila {i}.")
        raw = row[key]
        if raw is None or str(raw).strip() == "":
            continue
        try:
            values.append(float(raw))
        except ValueError:
            raise ValueError(
                f"Valor no numèric a la fila {i}, clau '{key}': {raw!r}"
            ) from None
    if not values:
        raise ValueError(f"No hi ha valors numèrics per a la clau '{key}'.")
    return values


def mean(data: List[Dict], key: str) -> float:
    """Retorna la mitjana aritmètica dels valors de `key`."""
    values = _extract_values(data, key)
    return sum(values) / len(values)


def median(data: List[Dict], key: str) -> float:
    """Retorna la mediana dels valors de `key`."""
    values = sorted(_extract_values(data, key))
    n = len(values)
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2