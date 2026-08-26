# Call Transcript Action Agent

[English](README.md) | [Español](README.es.md)

Una base determinista que convierte transcripciones de llamadas o reuniones en acciones estructuradas, responsables, fechas, preguntas abiertas, riesgos y decisiones.

## Qué hace

- Reconoce patrones explícitos de compromiso en inglés y español.
- Separa acciones, preguntas, riesgos y decisiones.
- Conserva la oración original para auditoría.

## Inicio rápido

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
call-transcript-action-agent examples/transcript.txt
```

## Ejemplo

```text
Responsable: Alicia
Tarea: enviar la propuesta revisada
Fecha: 2026-09-02
```

## Diseño

El proyecto expone un núcleo determinista en Python y una interfaz de línea de comandos pequeña. No requiere servicios externos y puede ampliarse mediante adaptadores sin modificar su lógica de decisión.

## Límites

- Solo se extraen patrones lingüísticos explícitos.
- Las fechas relativas se conservan como texto y no se resuelven en una zona horaria.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Autor

Carlos Perasso

## Licencia

MIT
