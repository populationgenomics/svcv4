# svcv4

A Python package for the ACMG/AMP/CAP/ClinGen Sequence Variant Classification framework, version 4 (SVCv4), in its
[pilot form](https://calculator.clinicalgenome.org/v4/pilot/ui/classification). It is meant to hold the framework's
evidence codes and decision tables, and the arithmetic that turns the rows a classifier chose into points and a class,
so that a curator's worksheet and a program that classifies variants compute the same result from the same code.

The repository is being set up. The package installs and does nothing yet; the tables and the computation arrive by pull
request.

## Provenance

The Centre for Population Genomics maintains this package. It is not a product of ClinGen or of the SVCv4 working group,
and the working group has not reviewed it. The tables are the maintainers' own transcription of the pilot's public
calculator and documents.

The pilot is a draft. Its values are expected to change before the framework is published, so nothing computed with this
package is a classification for clinical use.

## Development

The project is managed with [uv](https://docs.astral.sh/uv/).

```sh
uv sync --locked --group lint
uv run pre-commit install
uv run pytest
```

`uv run pre-commit run --all-files` runs the same static checks as CI: ruff, pyright and the formatters.

Dependency resolution ignores releases younger than seven days (`exclude-newer` in `pyproject.toml`), and Dependabot
waits the same period. `CLAUDE.md` holds the rules of the repository, and `REVIEW.md` says what a review reports.

## Licence

Apache-2.0; see [LICENSE](LICENSE).
