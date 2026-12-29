"""Demo offline do cálculo de prazo em dias úteis.

Uso::

    python run.py
"""

from __future__ import annotations

from datetime import date

from sla import calcular_prazo


def main() -> int:
    """Executa a demo e imprime os prazos calculados.

    Returns:
        ``0`` em sucesso.
    """
    inicio = date(2026, 12, 4)
    print("sexta + 1 dia útil:", calcular_prazo(inicio, 1))
    print("sexta + 2 dias úteis:", calcular_prazo(inicio, 2))
    print(
        "com feriado em 2026-12-08:",
        calcular_prazo(date(2026, 12, 7), 1, [date(2026, 12, 8)]),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
