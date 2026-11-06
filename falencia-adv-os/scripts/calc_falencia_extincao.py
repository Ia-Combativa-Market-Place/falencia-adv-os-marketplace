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

DESCRICAO = "H05: comparação estrita do pagamento elegível com 25% da base quirografária."
CONTA = "H05"
REGRA = "LRF art.158 II: após realizado todo o ativo, mais de 25% dos créditos quirografários; depósito facultado; depende de sentença do art.159."
FONTE = "context/lei-11101-compilada.md:2995-2999; context/lei-11101-compilada.md:3023"
FORMULA = "Com ativo realizado e base Q válida > 0: r = pago/Q ×100; comparar pago ×100 > Q ×25, sem arredondar antes [VERIFICAR]. Base zero: não dividir; requer enquadramento jurídico."

NUMEROS = {
    'percentual': ('r = pago / base quirografária × 100, apresentado com duas casas quando exato (art. 158 II)', 'context/lei-11101-compilada.md:2995-2999'),
    'percentual_exato': ('r = pago / base quirografária × 100, sem arredondar (art. 158 II)', 'context/lei-11101-compilada.md:2995-2999'),
    'supera_25': ('pago × 100 > base × 25, antes de arredondar: precisa ser mais de 25%; igualdade não supera (art. 158 II)', 'context/lei-11101-compilada.md:2995-2999'),
}

def calcular(obj, entrada):
    base = moeda(entrada.get("quirografarios"), "quirografarios")
    pago = moeda(entrada.get("pago"), "pago")
    premissa(entrada, "ativo_realizado")
    premissa(entrada, "regime_confirmado")
    if base == 0:
        raise Pendente("Base quirografária zero: sem divisão; conferir enquadramento jurídico, inclusive depósito facultado no art.158 II.", "PENDENTE DE FONTE")
    if pago > base:
        raise EntradaInvalida("Pagamento elegível não pode superar a base quirografária informada.")
    percentual = pago / base * Decimal("100")
    supera = pago * Decimal("100") > base * Decimal("25")
    apresentado = dinheiro(percentual) if percentual == percentual.quantize(Decimal("0.01")) else format(percentual.normalize(), "f")
    return {"percentual": apresentado, "percentual_exato": format(percentual.normalize(), "f"), "supera_25": supera}, [
        "Ativo realizado, base, pagamento elegível e regime confirmados pelo advogado; script não comprova os fatos.",
        f"r = {dinheiro(pago)} / {dinheiro(base)} × 100 = {format(percentual.normalize(), 'f')}% (sem arredondar a comparação).",
        f"Teste antes de arredondar: P ×100 > Q ×25 = {supera}; igualdade não supera 25%.",
        "É facultado ao falido depósito para atingir a porcentagem; a conta não define o direito nem declara extinção. Conferir prova, hipótese legal e sentença."]

if __name__ == "__main__":
    sys.exit(executar())
