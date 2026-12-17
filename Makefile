.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1298 demo
grafico:
	./bin/ara1298 grafico assets/grafico.svg
serve:
	./bin/ara1298 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1298 grafico "$${TMPDIR:-/tmp}/ara1298-grafico-check.svg"
	diff assets/grafico.svg "$${TMPDIR:-/tmp}/ara1298-grafico-check.svg"
	./bin/ara1298 demo > /dev/null
	./bin/ara1298 automate exemplo/loja.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
