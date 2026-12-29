# Plano — prazo em dias úteis

## Abordagem

1. Escrever os testes primeiro (red): 6 casos cobrindo sexta→segunda, feriado,
   início no fim de semana, múltiplos dias e entrada inválida.
2. Implementar o loop mínimo que avança dia a dia até consumir `dias_uteis`.
3. Refatorar nomes e docstrings; rodar `pytest` e `ruff`.

## Testes planejados (red)

- `test_sexta_mais_um_dia_util_vira_segunda`
- `test_pula_feriado`
- `test_dois_dias_uteis`
- `test_inicio_no_fim_de_semana`
- `test_dias_uteis_invalido`
- `test_feriados_como_conjunto`

## Riscos

- Complexidade O(dias) em intervalos longos — aceitável para SLA (≤ 30 dias);
  se crescer, trocar por aritmética de semanas.
- Feriado municipal não é conhecido pela biblioteca: responsabilidade do chamador.
