#!/usr/bin/env python3
"""Aritmética condicionada de falência; stdlib, sem rede, saída operacional JSON."""
import argparse
import json
import re
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP, getcontext
from pathlib import Path

getcontext().prec = 80
VERSAO = "0.1.0"
AVISO = "Aguarda conferência do Doc; aritmética condicionada, não parecer nem decisão judicial."

class EntradaInvalida(ValueError):
    pass

class Pendente(ValueError):
    def __init__(self, mensagem, estado="PENDENTE DE PROVA"):
        super().__init__(mensagem)
        self.estado = estado

class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise EntradaInvalida("Argumentos inválidos; use --help.")

def moeda(valor, campo):
    if valor is None:
        raise Pendente(f"Falta {campo}.", "PENDENTE DE FONTE" if campo in ("salario_minimo", "sm_ficticio") else "PENDENTE DE PROVA")
    if not isinstance(valor, str) or not re.fullmatch(r"[0-9]{1,24}(?:\.[0-9]{1,2})?", valor):
        raise EntradaInvalida(f"{campo}: exigir moeda em string decimal não negativa, com até duas casas.")
    return Decimal(valor)

def dinheiro(valor):
    return format(valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), ".2f")

def premissa(entrada, campo, estado="PENDENTE DE PROVA"):
    valor = entrada.get(campo)
    if valor is None:
        raise Pendente(f"Confirmar {campo}.", estado)
    if valor is False:
        raise Pendente(f"Premissa {campo} não atendida; o script não conclui o enquadramento jurídico.", estado)
    if valor is not True:
        raise EntradaInvalida(f"{campo}: exigir booleano verdadeiro ou falso.")

def sem_float(valor):
    raise EntradaInvalida("Números decimais JSON são recusados; use string monetária.")

def sem_constante(valor):
    raise EntradaInvalida("Constante JSON inválida.")

def chaves_unicas(pares):
    saida = {}
    for chave, valor in pares:
        if chave in saida:
            raise EntradaInvalida("Chave JSON repetida.")
        saida[chave] = valor
    return saida

def carregar(caminho):
    if not caminho:
        raise Pendente("Informar --entrada com arquivo JSON ou - para stdin.")
    try:
        if caminho == "-":
            texto = sys.stdin.read(1048577)
        else:
            with Path(caminho).open(encoding="utf-8") as arquivo:
                texto = arquivo.read(1048577)
    except (OSError, UnicodeError):
        raise Pendente("Arquivo de entrada indisponível ou ilegível.")
    if len(texto) > 1048576:
        raise EntradaInvalida("JSON excede o limite de 1 MiB.")
    try:
        obj = json.loads(texto, parse_float=sem_float, parse_constant=sem_constante, object_pairs_hook=chaves_unicas)
    except (json.JSONDecodeError, RecursionError):
        raise EntradaInvalida("JSON inválido.")
    if not isinstance(obj, dict):
        raise EntradaInvalida("A raiz JSON deve ser objeto.")
    return obj

def validar_envelope(obj):
    if "ficticio" not in obj:
        raise Pendente("Declarar ficticio como verdadeiro ou falso.")
    if not isinstance(obj["ficticio"], bool):
        raise EntradaInvalida("ficticio deve ser booleano.")
    entrada = obj.get("entrada")
    if entrada is None:
        raise Pendente("Falta objeto entrada.")
    if not isinstance(entrada, dict):
        raise EntradaInvalida("entrada deve ser objeto.")
    if obj["ficticio"]:
        return entrada
    estado_fonte = "PENDENTE DE FONTE" if CONTA in ("H02", "H04") else "PENDENTE DE PROVA"
    fonte = obj.get("fonte_parametros")
    if fonte is None:
        raise Pendente("Falta fonte_parametros documental confirmada.", estado_fonte)
    if not isinstance(fonte, dict):
        raise EntradaInvalida("fonte_parametros deve ser objeto.")
    for campo in ("documento", "localizador"):
        if not isinstance(fonte.get(campo), str) or not fonte[campo].strip():
            raise Pendente(f"Falta fonte_parametros.{campo}.", estado_fonte)
    premissa(fonte, "confirmado", estado_fonte)
    datas = {}
    for campo in ("data_base", "vigencia_inicio", "vigencia_fim"):
        if fonte.get(campo) is None:
            raise Pendente(f"Falta fonte_parametros.{campo}.", estado_fonte)
        if not isinstance(fonte[campo], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fonte[campo]):
            raise EntradaInvalida(f"Data inválida em {campo}.")
        try:
            datas[campo] = date.fromisoformat(fonte[campo])
        except ValueError:
            raise EntradaInvalida(f"Data inválida em {campo}.")
    if datas["vigencia_inicio"] > datas["vigencia_fim"]:
        raise EntradaInvalida("Intervalo de vigência invertido.")
    if not datas["vigencia_inicio"] <= datas["data_base"] <= datas["vigencia_fim"]:
        raise Pendente("Parâmetro fora do intervalo de vigência declarado.", estado_fonte)
    if "sm_ficticio" in entrada:
        raise EntradaInvalida("sm_ficticio só é aceito quando ficticio é verdadeiro.")
    return entrada

def salario(obj, entrada):
    campo = "sm_ficticio" if obj["ficticio"] else "salario_minimo"
    valor = moeda(entrada.get(campo), campo)
    if valor == 0:
        raise EntradaInvalida("Salário mínimo deve ser positivo.")
    return valor

def por_numero(resultado):
    """Contrato v2: cada número do resultado sai com a regra e a fonte que o produziram."""
    return {chave: dict(zip(("regra", "fonte"), NUMEROS[chave])) for chave in resultado}

def build_parser():
    """Expõe a interface para auditoria sem executar o cálculo."""
    parser = Parser(description=DESCRICAO)
    parser.add_argument("--entrada", metavar="JSON", help="Caminho do JSON de entrada ou - para stdin")
    parser.add_argument("--versao", action="store_true", help="Mostra a versão do script em JSON e sai")
    return parser

def executar():
    try:
        args = build_parser().parse_args()
        if args.versao:
            print(json.dumps({"versao": VERSAO, "conta": CONTA, "script": Path(__file__).name}, ensure_ascii=False))
            return 0
        obj = carregar(args.entrada)
        entrada = validar_envelope(obj)
        resultado, memoria = calcular(obj, entrada)
        saida = {"versao": VERSAO, "conta": CONTA, "ficticio": obj["ficticio"], "parametros": entrada,
                 "parametros_usados": {"ficticio": obj["ficticio"], "entrada": entrada, "fonte_parametros": obj.get("fonte_parametros")},
                 "fonte_parametros": obj.get("fonte_parametros"), "regra": REGRA, "fonte": FONTE,
                 "resultado": resultado, "regra_e_fonte_por_numero": por_numero(resultado), "memoria": memoria, "aviso": AVISO,
                 "limite": "O script não valida autenticidade documental, elegibilidade jurídica ou atualização da norma; revisão humana e revisão final do plugin são obrigatórias."}
        print(json.dumps(saida, ensure_ascii=False, allow_nan=False))
        return 0
    except Pendente as exc:
        print(json.dumps({"versao": VERSAO, "conta": CONTA, "estado": exc.estado, "pendencia": str(exc),
                          "formula_aberta": FORMULA, "regra": REGRA, "fonte": FONTE, "aviso": AVISO}, ensure_ascii=False))
        return 3
    except (EntradaInvalida, ValueError, TypeError, ArithmeticError) as exc:
        print(json.dumps({"versao": VERSAO, "conta": CONTA, "erro": str(exc), "aviso": AVISO}, ensure_ascii=False))
        return 2
    except Exception:
        print(json.dumps({"versao": VERSAO, "conta": CONTA, "erro": "Falha inesperada no cálculo; conferir a entrada e encaminhar à revisão.", "aviso": AVISO}, ensure_ascii=False))
        return 2

DESCRICAO = "H04: teto do art. 83 I ou limite salarial do art. 151, sem misturar objetos."
CONTA = "H04"
REGRA = "LRF arts. 83 I/VI c e 151: 150 SM por credor trabalhista comum; 5 SM por trabalhador no salário elegível dos três meses anteriores."
FONTE = "context/lei-11101-compilada.md:2120-2122; context/lei-11101-compilada.md:2188-2190; context/lei-11101-compilada.md:2964"
FORMULA = "Art.83: teto = 150 × SM; parcela = menor(crédito elegível,teto); excedente = crédito − parcela. Art.151: limite = 5 × SM; parcela = menor(salário elegível,limite); confrontar caixa [VERIFICAR]."

NUMEROS = {
    'modo': ('modo escolhido pelo advogado: art83 ou art151, sem misturar os dois objetos', 'entrada do caso'),
    'teto': ('art83: 150 × SM por credor; art151: 5 × SM por trabalhador', 'context/lei-11101-compilada.md:2120-2122; context/lei-11101-compilada.md:2964'),
    'parcela': ('menor(crédito elegível, teto de 150 SM) (art. 83 I)', 'context/lei-11101-compilada.md:2120-2122'),
    'excedente': ('crédito − parcela: excedente trabalhista vai a quirografário (art. 83 VI c)', 'context/lei-11101-compilada.md:2188-2190'),
    'parcela_elegivel': ('menor(salário elegível dos três meses anteriores, 5 SM) (art. 151)', 'context/lei-11101-compilada.md:2964'),
    'saldo_fora_do_limite': ('salário elegível − parcela elegível; fora do pagamento antecipado do art. 151', 'context/lei-11101-compilada.md:2964'),
    'caixa_informado': ('caixa disponível informado pelo advogado; dado do caso, não conferido pelo script', 'entrada do caso'),
    'caixa_suficiente_para_esta_parcela': ('caixa ≥ parcela elegível: o art. 151 condiciona o pagamento à disponibilidade em caixa', 'context/lei-11101-compilada.md:2964'),
}

def calcular(obj, entrada):
    credito = moeda(entrada.get("credito"), "credito")
    sm = salario(obj, entrada)
    premissa(entrada, "regime_novo_confirmado")
    modo = entrada.get("modo")
    if modo is None:
        raise Pendente("Escolher modo art83 ou art151.")
    if modo not in ("art83", "art151"):
        raise EntradaInvalida("modo deve ser art83 ou art151.")
    natureza = entrada.get("natureza")
    if natureza is None:
        raise Pendente("Confirmar natureza do crédito.")
    if modo == "art83":
        if natureza != "trabalhista comum, não acidente":
            raise Pendente("Natureza fora do teto trabalhista comum: acidente de trabalho não recebe teto de 150 SM; exige enquadramento próprio.", "PENDENTE DE FONTE")
        teto = Decimal("150") * sm
        parcela = min(credito, teto)
        excedente = credito - parcela
        return {"modo": modo, "teto": dinheiro(teto), "parcela": dinheiro(parcela), "excedente": dinheiro(excedente)}, [
            "Uma conta por credor, com natureza e data-base do SM previamente confirmadas.",
            f"Teto = 150 × {dinheiro(sm)} = {dinheiro(teto)}.",
            f"Parcela = menor({dinheiro(credito)}, {dinheiro(teto)}) = {dinheiro(parcela)}.",
            f"Excedente = {dinheiro(credito)} − {dinheiro(parcela)} = {dinheiro(excedente)}.",
            "Não aplica esse teto a acidente de trabalho nem o confunde com pagamento salarial do art.151."]
    if natureza != "estritamente salarial":
        raise EntradaInvalida("Art.151 exige natureza estritamente salarial.")
    premissa(entrada, "periodo_tres_meses_confirmado")
    caixa = moeda(entrada.get("caixa"), "caixa")
    teto = Decimal("5") * sm
    parcela = min(credito, teto)
    return {"modo": modo, "teto": dinheiro(teto), "parcela_elegivel": dinheiro(parcela),
            "saldo_fora_do_limite": dinheiro(credito-parcela), "caixa_informado": dinheiro(caixa),
            "caixa_suficiente_para_esta_parcela": caixa >= parcela}, [
        "Uma conta por trabalhador, apenas salários elegíveis dos três meses anteriores à quebra; prova e data-base confirmadas.",
        f"Limite = 5 × {dinheiro(sm)} = {dinheiro(teto)}.",
        f"Parcela elegível = menor({dinheiro(credito)}, {dinheiro(teto)}) = {dinheiro(parcela)}.",
        f"Caixa informado = {dinheiro(caixa)}; cobre esta parcela = {caixa >= parcela}.",
        "Não ordena pagamento e não aloca caixa entre vários trabalhadores ou classes; insuficiência exige decisão e revisão humana."]

if __name__ == "__main__":
    sys.exit(executar())
