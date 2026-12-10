"""Archivo de documentos ya contabilizados: nombre normalizado y carpeta AÑO/TRIMESTRE/ENTIDAD."""

import re
import shutil
import unicodedata
from pathlib import Path

from .entidades import Entidad
from .fechas import trimestre_de


def _limpio(texto: str, largo: int = 40) -> str:
    t = unicodedata.normalize("NFD", texto or "")
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = re.sub(r"[^A-Za-z0-9-]+", "_", t).strip("_")
    return t[:largo] or "sin_nombre"


def nombre(fi, extension: str) -> str:
    """AAAA-MM-DD_emitida_2026-009_Danae_Urogenomics_S_L.pdf"""
    return f"{fi.fecha}_{fi.tipo}_{_limpio(fi.numero, 30)}_{_limpio(fi.tercero_nombre)}{extension.lower()}"


def archivar(origen: Path, fi, entidad: Entidad, base: str | Path = "documentos") -> Path:
    destino_dir = Path(base) / fi.fecha[:4] / f"{trimestre_de(fi.fecha)}T" / entidad.codigo
    destino_dir.mkdir(parents=True, exist_ok=True)
    destino = destino_dir / nombre(fi, Path(origen).suffix)
    n = 2
    while destino.exists():
        destino = destino.with_name(f"{destino.stem.rsplit('__', 1)[0]}__{n}{destino.suffix}")
        n += 1
    shutil.move(str(origen), destino)
    return destino
