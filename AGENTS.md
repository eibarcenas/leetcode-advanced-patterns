# AGENTS.md

Canonical agent instructions for this repository. `CLAUDE.md` imports this file; do not
duplicate rules there.

## What this repo is

A Spanish-language algorithm training course built around 24 LeetCode Medium/Hard
problems. It is not a solution dump. The product is the learning loop:

```
  docs/patrones/*.md   ->  the pattern, with ASCII diagrams
  dojo/                ->  blank templates the learner fills in
  tests/               ->  the same tests run against dojo/ or the reference
  arrays|strings|matrix ->  the reference solutions
```

## Language rule

This repo is the documented exception to the English-only house rule.

- **Spanish**: everything the learner reads. `README.md`, `docs/`, module docstrings,
  test names and failure messages, `Makefile` help text, tool output.
- **English**: identifiers, file and directory names, LeetCode problem titles, and this
  file. Function names match LeetCode exactly because the tests look them up by name.
- **Commit messages, PR titles and PR bodies: Spanish**, matching the product. This is
  deliberate and specific to this repo; every other repo stays English.

Never use the em dash, in any language.

## Layout

```
  arrays/ strings/ matrix/    reference solutions, split into medium/ and hard/
  dojo/                       mirror of the above, generated, bodies are stubs
  tests/                      one test_<problem>.py per problem, plus soporte.py
  docs/patrones/              14 pattern documents
  tools/                      generar_dojo.py, estres.py, aplicar_encabezados.py
  utils/                      ListNode, TreeNode, small helpers
```

`tests/soporte.py` holds `CATALOGO`: short problem name -> path without extension. It is
the single registry. Every tool reads it.

## Commands

Always use `make`. Never call the scripts directly except when debugging.

```
  make test                      unittest against the reference solutions
  make dojo [P=<problem>]        the same tests against dojo/
  make dojo-init                 create missing dojo templates
  make dojo-reset P=<problem>    regenerate one template, discarding the attempt
  make estres P=<problem> [N=]   random differential testing, dojo vs reference
  make diff P=<problem>          diff the learner's file against the reference
  make ver P=<problem>           print the reference solution
  make check                     compileall + the full suite
```

No dependencies. Python 3.10+, stdlib `unittest` only. Do not introduce pytest, a
requirements file, or a virtualenv: `git clone && make test` must work as is.

## Adding a problem

1. Write `<category>/<difficulty>/<snake_case_name>.py` with the standard docstring
   header (see below) and the LeetCode function name unchanged.
2. Register it in `CATALOGO` in `tests/soporte.py`.
3. Write `tests/test_<name>.py` subclassing `CasoDeProblema`. Include every LeetCode
   example plus the edge cases the header's TRAMPAS section names. Verify expected
   values independently (brute force in a scratch script), never by running the solution
   you are testing. That is test theater.
4. Add a random generator to `GENERADORES` in `tools/estres.py`.
5. `make dojo-init` to create the template.
6. Add it to `docs/ruta-de-estudio.md` and to the pattern document's problem table.
7. `make check`.

## The docstring header

Every solution's module docstring follows this exact shape. `tools/generar_dojo.py`
parses it: it keeps everything up to `=== CUÁNDO RECONOCERLO ===`, drops the `Patrón:`
line, and reads `Doc:` to point the learner at the right pattern document. Breaking the
section markers breaks the generator.

```
  LeetCode: <english title>
  Dificultad: Medium | Hard
  Patrón: <spanish pattern name>
  Link: <leetcode url>
  Doc: docs/patrones/<file>.md

  === ENUNCIADO ===
  === CUÁNDO RECONOCERLO ===
  === IDEA ===
  === TRAZA ===
  === COMPLEJIDAD ===
  === TRAMPAS ===
```

Function and class docstrings are one line: the header is the single source of truth.
`tools/aplicar_encabezados.py` applies both changes from a spec file.

## ASCII diagrams

They are the point of this repo, not decoration. Rules that keep them useful:

- A diagram must show the mechanism, not restate the prose. A traced example with real
  numbers beats a picture of a data structure.
- Verify every traced value by running it. Hand-computed traces in this repo have been
  wrong before; brute force the example in a scratch script and compare.
- No backslashes inside Python docstrings: they trigger invalid-escape warnings. Use
  `|`, `/`, `-`, `+`, `^`, `v`.
- Box-drawing characters are fine in Markdown and in the Makefile. Keep the box width
  consistent; check with `len()` on the rendered line, not by eye.

## Verification before any commit

```
  make check
```

Both must be green: `compileall` and all tests. Then verify the dojo still fails for
every unimplemented problem, because a dojo that passes is a dojo that teaches nothing:

```
  make dojo        # expect: FAILED (errors=<number of tests>)
```
