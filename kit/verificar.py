"""Verifica a cobertura da ficha antes de encaminhar uma proposta AL5."""
import argparse
import json
import sys
from pathlib import Path

ETAPAS = ("questionar", "eliminar", "simplificar", "acelerar", "automatizar")
CONTROLES = (
    "observabilidade", "recuperacao", "aprendizado", "validacao_independente",
    "quarentena", "reversao", "revisao_utilidade",
)


def objeto(valor, campo):
    if not isinstance(valor, dict):
        raise ValueError(f"{campo} deve ser um objeto")
    return valor


def tem_texto(dados, chave):
    valor = dados.get(chave, "")
    if not isinstance(valor, str):
        raise ValueError(f"{chave} deve ser texto")
    return bool(valor.strip())


def avaliar(dados):
    dados = objeto(dados, "ficha")
    for campo in ("rotina", "responsavel"):
        if not tem_texto(dados, campo):
            raise ValueError(f"preencha {campo}")

    nivel = dados.get("nivel_proposto")
    if nivel not in ("AL1", "AL2", "AL3", "AL4", "AL5"):
        raise ValueError("nivel_proposto deve ser AL1, AL2, AL3, AL4 ou AL5")
    aprovacao = dados.get("exige_aprovacao_previa")
    if type(aprovacao) is not bool:
        raise ValueError("exige_aprovacao_previa deve ser true ou false")
    if aprovacao and nivel in ("AL4", "AL5"):
        return "MANTER APROVAÇÃO PRÉVIA", ["Use até AL3 para a ação em questão."], 1
    if nivel != "AL5":
        return "AL5 FORA DO ESCOPO", [], 0

    pendencias = []
    if not tem_texto(dados, "limite_operacional"):
        pendencias.append("limite_operacional")
    for grupo, campos in (("etapas", ETAPAS), ("controles", CONTROLES)):
        evidencias = objeto(dados.get(grupo, {}), grupo)
        for campo in campos:
            if not tem_texto(evidencias, campo):
                pendencias.append(f"{grupo}.{campo}")
    if pendencias:
        return "AGUARDA EVIDÊNCIAS", pendencias, 1
    return "ENCAMINHAR AO RESPONSÁVEL", [], 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ficha", type=Path)
    args = parser.parse_args()
    try:
        ficha = json.loads(args.ficha.read_text(encoding="utf-8"))
        estado, pendencias, codigo = avaliar(ficha)
    except (OSError, UnicodeError, ValueError) as erro:
        print(f"FICHA INVÁLIDA: {erro}", file=sys.stderr)
        return 2
    print(estado)
    for pendencia in pendencias:
        print(f"- {pendencia}")
    if estado == "ENCAMINHAR AO RESPONSÁVEL":
        print("Confira ordem, validade das referências e autorização antes de operar.")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
