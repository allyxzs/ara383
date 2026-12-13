# ARA 383 — Formas modulares em FriCAS

![logo](assets/logo.svg)

**A simetria, em vitral**

![demo](assets/demo.gif)

Um vitral de rosácea: cada painel é um vidro colorido chapado,
separado pelo chumbo escuro da simetria SL(2, ℤ). As séries de
Eisenstein E₄ e E₆, o Δ de Ramanujan, a função τ, o invariante j
e as dimensões dos espaços M_k e S_k — todo o núcleo matemático
em **FriCAS**, o sistema de álgebra computacional herdeiro do
Axiom, com aritmética inteira exata nas q-expansões.

![print](assets/print.png)

![gráfico](assets/grafico.svg)

## Perguntas e respostas

| Pergunta | Resposta |
|---|---|
| E₄ começa como? | 1 + **240**q + 2160q² + 6720q³ + 17520q⁴ + … |
| E₆ começa como? | 1 − **504**q − 16632q² − 122976q³ − … |
| De onde vêm 240 e −504? | 240 = −8/B₄ e −504 = −12/B₆, com B₄ = −1/30 e B₆ = 1/42 |
| τ(1), τ(2), τ(3)? | **1**, **−24**, **252** |
| τ(6) e τ(10)? | τ(2)τ(3) = **−6048**; τ(2)τ(5) = **−115920** (multiplicatividade) |
| τ(4) pela relação de Hecke? | τ(2)² − 2¹¹ = **−1472** |
| Congruência de Ramanujan mod 691? | τ(2) ≡ σ₁₁(2) ≡ **667** (mod 691); 691 é o numerador de B₁₂ |
| Cota de Deligne para τ(7)? | \|τ(7)\| = 16744 ≤ 2·7^(11/2) = **88934,28** |
| j começa como? | q⁻¹ + **744** + **196884**q + 21493760q² + … |
| j(i), j(ρ), j(2i)? | **1728**, **0** e **287496** = 66³ |
| dim M₁₂ e dim S₁₂? | **2** e **1** — o Δ é a primeira forma cuspidal |
| dim M₂₄ e dim S₂₄? | **3** e **2** |

## Como rodar

Requer o FriCAS (Ubuntu 24.04: `sudo apt-get install -y fricas`).
O lançador procura, nesta ordem: `$FRICAS_BIN`,
`~/fricas-ara383/usr/bin/fricas` (extração local dos `.deb`, sem
instalar nada no sistema) e `fricas` no PATH.

```sh
chmod +x bin/ara383
./bin/ara383 --version
./bin/ara383 demo
./bin/ara383 tau 7
make test
make serve   # http://127.0.0.1:3830
```

Saída real de `./bin/ara383 demo`:

```text
ARA 383 -- Formas modulares em FriCAS
A simetria, em vitral.

PAINEL 1 -- Eisenstein: divisores viram coeficientes
E4 = 1, 240, 2160, 6720, 17520, 30240, 60480 + ...
E6 = 1, -504, -16632, -122976, -532728, -1575504, -4058208 + ...
240 = -8/B4 e -504 = -12/B6, com B4 = -1/30 e B6 = 1/42

PAINEL 2 -- Delta e tau de Ramanujan
Delta = (E4^3 - E6^2)/1728 = q prod (1 - q^m)^24
tau(1..10) = 1, -24, 252, -1472, 4830, -6048, -16744, 84480, -113643, -115920
tau(6) = tau(2) tau(3) = -6.048; tau(4) = tau(2)^2 - 2^11 = -1.472
|tau(7)| = 16.744 <= 2*7^(11/2) = 88934.28 (Deligne)
tau(2) = sigma_11(2) (mod 691): 667 = 667; 691 e o numerador de B12

PAINEL 3 -- O invariante j
j = q^-1 + 744 + 196.884 q + 21.493.760 q^2 + ...
j(i) = 1728.000000, j(rho) = 0.000000, j(2i) = 287496.000000

PAINEL 4 -- Dimensoes
dim M_12 = 2, dim S_12 = 1 (Delta); dim M_24 = 3, dim S_24 = 2
Cada painel e um vidro; o chumbo e a simetria SL(2, Z).
```

## Comandos

| Comando | O que faz |
|---|---|
| `--version` | `ARA 383 1.0.0` |
| `demo` | demonstração determinística nos quatro painéis |
| `eisenstein [n]` | tabela σ₃/σ₅ e coeficientes de E₄/E₆ até qⁿ |
| `delta [n]` | τ(1..n) por (E₄³−E₆²)/1728 conferido contra o produto |
| `tau [n]` | τ(n), multiplicatividade/Hecke, Deligne, congruência 691 |
| `jota` | série de j e valores em i, ρ = e^(2πi/3) e 2i |
| `dimensoes` | dim M_k e dim S_k para k par até 24, com bases |
| `grafico` | SVG: barras de τ(1..12) e curva j(iy) em log₁₀ |
| `pagina` | página HTML do vitral de rosácea |
| `api <rota> [n]` | JSON (rotas abaixo) |
| `testes` | 95 verificações internas em FriCAS |
| `serve [--port 3830]` | web em 127.0.0.1:3830 |
| `ajuda` | ajuda completa |

## Web e API

`make serve` sobe em `http://127.0.0.1:3830` (só localhost). A
página é gerada pelo núcleo FriCAS; `src/web.py` é apenas um
despachante HTTP documentado, porque o FriCAS de linha de comando
não expõe servidor HTTP — nenhuma conta é feita em Python.

Rotas JSON: `/api/resumo`, `/api/eisenstein?n=8`, `/api/delta?n=12`,
`/api/tau?n=7`, `/api/jota`, `/api/dimensoes?n=12`.
`n` fora de 0–30 devolve 400, rota desconhecida 404 e métodos
diferentes de GET devolvem 405.

Exemplo real de `/api/tau?n=7`:

```json
{"n":7,"tau":-16744,"primo":true,"cota_deligne":88934.28}
```

## Testes

```sh
make test
```

95 verificações internas em FriCAS (coeficientes de E₄/E₆/Δ/j,
produto contra (E₄³−E₆²)/1728, multiplicatividade, Hecke,
congruência módulo 691, dimensões, Bernoulli, j(i)/j(ρ)/j(2i),
cota de Deligne) mais testes de integração da CLI, com o
`grafico.svg` conferido byte a byte contra o gerado pelo núcleo.

## Estrutura

```text
bin/ara383            lançador (acha o FriCAS, monta o driver)
src/ara383.input      núcleo inteiro em FriCAS
src/web.py            despachante HTTP mínimo (só entrega o núcleo)
tests/testes.sh       integração
tools/make_gifs.py    gera demo.gif e print.png (820x460) da demo
assets/               logo.svg, demo.gif, print.png, grafico.svg
```

## Ressalvas

- O FriCAS interativo imprime banner, prompts e tipos; o núcleo
  acumula a saída e o driver do lançador grava em arquivo
  temporário, entregando só a saída real e o código de saída.
  `open`/`writeLine!` dentro de função compilada do FriCAS 1.3.10
  quebra (`Too few return values`), por isso a gravação fica no
  nível superior do driver.
- O driver usa `)set functions compile off`: as funções rodam
  interpretadas, com o mesmo resultado e partida mais rápida.
- A avaliação numérica (j(i), j(ρ), j(2i)) soma 60 termos da
  q-expansão em `Complex Float`; as q-expansões em si são inteiras
  exatas.
- FriCAS não consta no GitHub Linguist, então o núcleo `.input`
  fica fora da barra de linguagens do repositório (teto conhecido,
  como Singular e Maxima); não forçamos um rótulo errado via
  `.gitattributes`.

## Licença

MIT © 2026 allyxzs
