#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 22:06:46 2026

@author: francescaroles
"""

"""datalib: càrrega i anàlisi bàsica de dades CSV."""
from .loader import load_csv
from .stats import mean, median

__all__ = ["load_csv", "mean", "median"]