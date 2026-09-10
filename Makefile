PY := python3
N  ?= 300

.DEFAULT_GOAL := help

.PHONY: help test dojo dojo-init dojo-reset diff estres ruta ver check

help:
	@echo ""
	@echo "  ┌──────────────────────────────────────────────────────────────────┐"
	@echo "  │  LeetCode Advanced Patterns  ·  entrenamiento en español         │"
	@echo "  └──────────────────────────────────────────────────────────────────┘"
	@echo ""
	@echo "  ESTUDIAR"
	@echo "    make ruta                      la ruta de seis semanas"
	@echo "    make ver P=word_break          abrir la solución de referencia"
	@echo ""
	@echo "  PRACTICAR   (tu código vive en dojo/, con la misma estructura)"
	@echo "    make dojo                      correr TUS soluciones contra los tests"
	@echo "    make dojo P=word_break         solo un problema"
	@echo "    make estres P=word_break       comparar contra la referencia con"
	@echo "                                   entradas aleatorias (N=$(N) casos)"
	@echo "    make diff P=word_break         tu versión contra la de referencia"
	@echo ""
	@echo "  MANTENIMIENTO"
	@echo "    make test                      tests contra las soluciones de referencia"
	@echo "    make dojo-init                 crear las plantillas que falten"
	@echo "    make dojo-reset P=word_break   borrar tu intento y empezar de cero"
	@echo "    make check                     comprobar que todo compila"
	@echo ""

test:
	@$(PY) -m unittest discover -s tests -t . -v

dojo:
ifdef P
	@DOJO=1 $(PY) -m unittest tests.test_$(P) -v
else
	@DOJO=1 $(PY) -m unittest discover -s tests -t . 2>&1 | tail -20
	@echo ""
	@echo "  Cada error de arriba es un problema que te falta. Elige uno:"
	@echo "      make dojo P=<nombre>"
endif

dojo-init:
	@$(PY) tools/generar_dojo.py

dojo-reset:
ifndef P
	@echo "uso: make dojo-reset P=<nombre del problema>"; exit 1
endif
	@$(PY) tools/generar_dojo.py $(P)

diff:
ifndef P
	@echo "uso: make diff P=<nombre del problema>"; exit 1
endif
	@ruta=$$($(PY) -c "from tests.soporte import CATALOGO; print(CATALOGO['$(P)'])") ; \
	 diff -u "$$ruta.py" "dojo/$$ruta.py" || true

estres:
ifndef P
	@$(PY) tools/estres.py
else
	@$(PY) tools/estres.py $(P) $(N)
endif

ruta:
	@cat docs/ruta-de-estudio.md

ver:
ifndef P
	@echo "uso: make ver P=<nombre del problema>"; exit 1
endif
	@ruta=$$($(PY) -c "from tests.soporte import CATALOGO; print(CATALOGO['$(P)'])") ; \
	 cat "$$ruta.py"

check:
	@$(PY) -m compileall -q . > /dev/null && echo "todo compila"
	@$(PY) -m unittest discover -s tests -t . 2>&1 | tail -3
