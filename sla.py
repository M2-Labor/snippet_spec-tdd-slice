"""Cálculo de prazo em dias úteis (implementação da spec em docs/spec.md).

Pula sábados, domingos e feriados informados. A data de início não conta como
dia útil consumido: o prazo começa a contar a partir do dia seguinte.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date, timedelta


def _dia_util(dia: date, feriados: set[date]) -> bool:
    """Indica se a data é dia útil (segunda a sexta e fora de feriados)."""
    return dia.weekday() < 5 and dia not in feriados


def calcular_prazo(inicio: date, dias_uteis: int, feriados: Iterable[date] = ()) -> date:
    """Calcula a data de vencimento após ``dias_uteis`` dias úteis.

    Args:
        inicio: Data de abertura (não é contada).
        dias_uteis: Quantidade de dias úteis a somar (>= 1).
        feriados: Datas de feriado a pular.

    Returns:
        Data de vencimento.

    Raises:
        ValueError: Se ``dias_uteis`` for menor que 1.
    """
    if dias_uteis < 1:
        raise ValueError("dias_uteis deve ser >= 1")

    conjunto = set(feriados)
    cursor = inicio
    restantes = dias_uteis
    while restantes > 0:
        cursor += timedelta(days=1)
        if _dia_util(cursor, conjunto):
            restantes -= 1
    return cursor
