# Makefile do ARA 383 — Formas modulares em FriCAS.

.PHONY: build test demo grafico serve clean

build:
	./bin/ara383 --version

test:
	sh tests/testes.sh

demo:
	./bin/ara383 demo

grafico:
	./bin/ara383 grafico > assets/grafico.svg

serve:
	./bin/ara383 serve --port 3830

clean:
	rm -rf build .tmp383.*
