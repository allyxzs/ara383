#!/bin/sh
# Testes de integração do ARA 383.
set -eu
cd "$(dirname "$0")/.."
falhas=0
total=0
conferir() {
    total=$((total + 1))
    if [ "$1" = "$2" ]; then
        :
    else
        falhas=$((falhas + 1))
        echo "FALHOU: $3 (esperado [$2], obtido [$1])"
    fi
}
contem() {
    total=$((total + 1))
    case "$1" in
        *"$2"*) : ;;
        *) falhas=$((falhas + 1)); echo "FALHOU: $3 não contém [$2]" ;;
    esac
}

conferir "$(./bin/ara383 --version)" "ARA 383 1.0.0" "versão"
demo=$(./bin/ara383 demo)
contem "$demo" "E4 = 1, 240, 2160, 6720" "demo E4"
contem "$demo" "E6 = 1, -504, -16632" "demo E6"
contem "$demo" "tau(1..10) = 1, -24, 252, -1472, 4830" "demo tau"
contem "$demo" "j(i) = 1728.000000" "demo j(i)"
contem "$demo" "j(2i) = 287496.000000" "demo j(2i)"
contem "$(./bin/ara383 eisenstein 4)" "240 = -8/B4" "eisenstein"
contem "$(./bin/ara383 delta 5)" "tau(1..5) = 1, -24, 252, -1472, 4830" "delta"
contem "$(./bin/ara383 tau 7)" "tau(7) = -16.744" "tau 7"
contem "$(./bin/ara383 tau 6)" "tau(6) = tau(2) tau(3)" "tau 6"
contem "$(./bin/ara383 jota)" "196.884" "jota"
contem "$(./bin/ara383 dimensoes)" "dim M_k" "dimensões"
contem "$(./bin/ara383 api resumo)" '"linguagem":"FriCAS"' "api resumo"
contem "$(./bin/ara383 api tau 7)" '"tau":-16744' "api tau"
contem "$(./bin/ara383 api dimensoes 12)" '"dim_S":1' "api dimensões"
contem "$(./bin/ara383 pagina)" "A simetria, em vitral" "página"
contem "$(./bin/ara383 ajuda)" "grafico" "ajuda"

# grafico.svg gerado pelo núcleo deve ser byte-idêntico ao versionado
./bin/ara383 grafico > /tmp/ara383-grafico-teste.svg
total=$((total + 1))
if ! cmp -s /tmp/ara383-grafico-teste.svg assets/grafico.svg; then
    falhas=$((falhas + 1)); echo "FALHOU: grafico.svg difere do gerado"
fi

# testes internos em FriCAS (95 verificações)
./bin/ara383 testes > /tmp/ara383-testes-teste.txt
contem "$(cat /tmp/ara383-testes-teste.txt)" "95/95" "testes FriCAS"

echo "Integração: $((total - falhas))/$total passaram"
[ "$falhas" -eq 0 ]
