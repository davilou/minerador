"""
Varredura automática: o que o app minera sozinho e quando. Regras puras; quem roda é app.py.

Roda ao abrir o app e, com a janela aberta, de hora em hora confere se já venceu.
Custo: ~350 unidades por idioma (5 idiomas ≈ 1.750/dia), de 10.000/dia divididos com o upload
do Jogada de Mestre (1.600 por vídeo).
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

CHAVE_META = "varredura_auto"  # quando a última varredura automática foi enfileirada
INTERVALO = timedelta(hours=24)
CONFERIR_A_CADA = timedelta(hours=1)

# Mesmos filtros das minerações manuais do nicho (#30-#32), com 40 resultados/termo da varredura
# por causa do 403 do YouTube em busca em massa (busca.py).
PARAMETROS: dict[str, Any] = {
    "categorias": ["economia_paises"],
    "idiomas": ["pt", "en", "es", "de", "fr"],
    "periodo": "30d_views",
    "por_termo": 40,
    "max_videos": 60,
    "min_views": 30_000,
    "idade_max_dias": 365,
    "candidatos": 0,  # só as sementes da categoria; a descoberta de nichos fica com o botão manual
}


def vencida(ultima: str | None, agora: datetime) -> bool:
    """Sem registro (nunca rodou) ou última há INTERVALO ou mais."""
    return ultima is None or agora - datetime.fromisoformat(ultima) >= INTERVALO
