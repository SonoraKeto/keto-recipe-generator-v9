from __future__ import annotations
from typing import Optional, Dict
import yaml, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / 'data'

def load_yaml(p: pathlib.Path) -> dict:
    return yaml.safe_load(p.read_text()) if p.exists() else {}

def normalize_volume_to_grams(name: str, amount: float, unit: str) -> Optional[float]:
    unit = (unit or '').lower()
    if unit in ('g','gram','grams'): return float(amount)
    if unit == 'kg': return float(amount) * 1000.0

    if unit in ('cup','cups','c','tbsp','tablespoon','tablespoons','tsp','teaspoon','teaspoons'):
        overrides = load_yaml(DATA / 'ingredient_overrides.yml')
        dens_over = load_yaml(DATA / 'density_overrides.yml')
        commons   = load_yaml(DATA / 'common_densities.yml')

        key_exact = name
        key_norm = name.lower().strip()

        dens = None
        if key_exact in overrides and 'density' in overrides[key_exact]:
            dens = overrides[key_exact]['density']
        elif key_norm in overrides and 'density' in overrides[key_norm]:
            dens = overrides[key_norm]['density']
        elif key_exact in dens_over:
            dens = dens_over[key_exact]
        elif key_norm in dens_over:
            dens = dens_over[key_norm]
        elif key_exact in commons:
            dens = commons[key_exact]
        elif key_norm in commons:
            dens = commons[key_norm]

        if not dens:
            return None

        if unit in ('cup','cups','c'):
            g = dens.get('cup_g')
        elif unit in ('tbsp','tablespoon','tablespoons'):
            g = dens.get('tbsp_g')
        else:
            g = dens.get('tsp_g')

        if g is None:
            return None
        return float(amount) * float(g)

    return None
