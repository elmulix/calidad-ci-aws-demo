# Calidad continua + despliegue a AWS · Demo Tema 6

[![Calidad y despliegue](https://github.com/elmulix/calidad-ci-aws-demo/actions/workflows/calidad.yml/badge.svg)](https://github.com/elmulix/calidad-ci-aws-demo/actions/workflows/calidad.yml)

Repositorio docente de **Entornos de Integración y Entrega Continua** (Maestría DevOps, UNIR), Tema 6: *evaluación y calidad del código*.
Una pequeña API de precios (escenario Buen Fin) en Python que solo llega a producción, una **AWS Lambda**, si pasa **cuatro controles de calidad**.

## Qué hay dentro

```
app/precios.py               # reglas de negocio (funciones puras)
app/handler.py               # punto de entrada de AWS Lambda
tests/                       # pruebas pytest (unitarias + handler)
.flake8                      # guía de estilo: PEP 8, 100 columnas, complejidad <= 8
.coveragerc / pytest.ini     # cobertura de líneas y ramas
sonar-project.properties     # análisis en SonarQube Cloud + espera del quality gate
.github/workflows/calidad.yml        # pipeline: lint -> test -> sonar -> deploy
.github/pull_request_template.md     # checklist de code review
.github/CODEOWNERS                   # revisores obligatorios
infra/bootstrap.yml          # CloudFormation: OIDC + rol IAM + Lambda + Function URL
```

## El pipeline

```mermaid
flowchart LR
  PR[push / PR] --> L[lint<br/>flake8]
  L --> T[test<br/>pytest + cobertura >= 80 %]
  T --> S[sonar<br/>quality gate]
  S -- solo main --> D[deploy<br/>OIDC -> Lambda]
  D --> K[smoke test<br/>Function URL]
  L -. falla .-> X[PR bloqueada]
  T -. falla .-> X
  S -. falla .-> X
```

| Control | Herramienta | Falla si… |
|---|---|---|
| Estilo | flake8 | hay líneas de más de 100 columnas, imports sin usar, complejidad > 8 |
| Pruebas | pytest | alguna prueba falla |
| Cobertura global | pytest-cov | la cobertura total baja del 80 % |
| Calidad del código nuevo | SonarQube Cloud | el quality gate *Sonar way* no se cumple (p. ej. cobertura del código nuevo < 80 %) |
| Revisión humana | PR + CODEOWNERS | nadie aprueba la PR |

El job `deploy` **no usa claves de AWS**: pide un token OIDC a GitHub y asume un rol IAM que solo confía en el entorno `produccion` de este repositorio.

## Ejecutar en local

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
flake8 app tests
pytest                     # 26 pruebas, 100 % de cobertura (líneas y ramas)
```

La guía completa de configuración (SonarQube Cloud, AWS y GitHub) está en las instrucciones del alumno.

> La rama `demo-gate-rojo` (PR #1) añade los «meses sin intereses» y un calendario de pagos con **pruebas incompletas**: `pytest` pasa (cobertura global 87 %), pero el **quality gate** falla por la cobertura del código nuevo.
>
> Ojo: SonarQube Cloud ignora las condiciones de cobertura y duplicación si el código nuevo tiene **menos de 20 líneas**. Por eso la PR de la demo añade algo más de 40.

---
Material docente · UNIR. GitHub Actions, SonarQube Cloud y AWS son herramientas externas al temario base; versiones verificadas en diciembre de 2026.
