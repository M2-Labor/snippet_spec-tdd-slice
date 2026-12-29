# Spec — prazo em dias úteis

## Problema

Chamados e contratos têm prazos em dias úteis; contar manualmente em calendário
gera erro (fins de semana e feriados esquecidos).

## História de usuário

Como analista de IP&D quero calcular a data de vencimento a partir de uma data
de abertura e de uma quantidade de dias úteis, considerando feriados locais.

## Critérios de aceite

- `calcular_prazo(inicio, dias_uteis, feriados)` retorna um `date`.
- Sábados, domingos e feriados não contam como dia útil.
- A data de início não é consumida (o 1º dia útil é o próximo dia útil após o início).
- `dias_uteis < 1` levanta `ValueError`.
- Aceita qualquer iterável de feriados (`list`, `set`).

## Fora de escopo

- Horário comercial parcial (ex.: 8h×18h).
- Feriados nacionais automáticos (o chamador fornece a lista).
- Fuso horário.
