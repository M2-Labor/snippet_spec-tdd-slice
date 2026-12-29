# spec-tdd-slice

![Banner](assets/banner.svg)

[![CI](https://github.com/M2-Labor/snippet_spec-tdd-slice/actions/workflows/ci.yml/badge.svg)](https://github.com/M2-Labor/snippet_spec-tdd-slice/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white) ![Tests](https://img.shields.io/badge/tests-6%20passed-brightgreen)

Fatia vertical com **spec → plano → tasks → TDD (red → green)**: uma feature
pequena (prazo em dias úteis) desenvolvida com testes primeiro e decisões
documentadas. Cobre "metodologia de trabalho, homologação e documentação".

## Em 30 segundos

- **Problema:** prazos em dias úteis são calculados de cabeça e erram feriados/fins de semana.
- **Decisão:** escrever spec + critérios de aceite, testes primeiro (red real), implementar o mínimo, documentar.
- **Prova:** 6 testes verdes; documentos `docs/spec.md`, `docs/plan.md`, `docs/tasks.md`.
- **Limitação:** escopo exemplo pequeno; não inclui horário comercial parcial nem calendário de feriados.

## Como rodar

```bash
python run.py
```

Testes:

```bash
python -m pytest -q --cov=sla --cov-report=term
```

## Evidência red → green

Verificado localmente (2026-12-29):

```text
# red (antes de sla.py existir)
$ python -m pytest -q
E   ModuleNotFoundError: No module named 'sla'
ERROR test_sla.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.81s

# green (após implementação)
$ python -m pytest -q
......                                                                   [100%]
6 passed in 0.03s
```

## Output real

```text
$ python run.py
sexta + 1 dia útil: 2026-12-07
sexta + 2 dias úteis: 2026-12-08
com feriado em 2026-12-08: 2026-12-09
```

## Estrutura

```text
docs/spec.md   # história, critérios de aceite, fora de escopo
docs/plan.md   # abordagem, testes planejados, riscos
docs/tasks.md  # checklist executado
sla.py         # implementação
run.py
test_sla.py
```
