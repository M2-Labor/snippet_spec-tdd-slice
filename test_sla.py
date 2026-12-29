"""Testes do prazo em dias úteis (escritos antes da implementação — TDD)."""

from __future__ import annotations

from datetime import date

import pytest

from sla import calcular_prazo


def test_sexta_mais_um_dia_util_vira_segunda() -> None:
    """Sexta-feira + 1 dia útil = segunda-feira."""
    assert calcular_prazo(date(2026, 12, 4), 1) == date(2026, 12, 7)


def test_pula_feriado() -> None:
    """Feriado no meio do intervalo é ignorado."""
    assert calcular_prazo(date(2026, 12, 7), 1, [date(2026, 12, 8)]) == date(2026, 12, 9)


def test_dois_dias_uteis() -> None:
    """Segunda + 2 dias úteis = quarta."""
    assert calcular_prazo(date(2026, 12, 7), 2) == date(2026, 12, 9)


def test_inicio_no_fim_de_semana() -> None:
    """Sábado + 1 dia útil = segunda."""
    assert calcular_prazo(date(2026, 12, 5), 1) == date(2026, 12, 7)


def test_dias_uteis_invalido() -> None:
    """Zero ou negativo levanta ValueError."""
    with pytest.raises(ValueError, match="dias_uteis"):
        calcular_prazo(date(2026, 12, 7), 0)
    with pytest.raises(ValueError, match="dias_uteis"):
        calcular_prazo(date(2026, 12, 7), -2)


def test_feriados_como_conjunto() -> None:
    """Aceita qualquer iterável de feriados."""
    assert calcular_prazo(date(2026, 12, 7), 1, {date(2026, 12, 8)}) == date(2026, 12, 9)
