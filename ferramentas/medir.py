#!/usr/bin/env python3
"""Mede, nos registros locais do Claude Code, se um modelo caiu para outro, recusou ou rodou fora do esforço padrão.

Só lê. Não usa rede, não chama modelo e só imprime contagens: nada de caminho, nome de projeto ou texto de conversa.
Uso: python3 ferramentas/medir.py [--dias 3] [--modelo claude-opus-5-6] [--raiz PASTA]...
"""
import argparse
import collections
import glob
import json
import os
import time


def ler_arquivo(caminho):
    """Respostas do assistente, uma por id de mensagem, na ordem do arquivo."""
    vistos = set()
    with open(caminho, errors="ignore") as f:
        for n, linha in enumerate(f):
            if '"assistant"' not in linha:
                continue
            try:
                j = json.loads(linha)
            except json.JSONDecodeError:
                continue
            m = j.get("message") if isinstance(j, dict) else None
            if not isinstance(m, dict) or j.get("type") != "assistant":
                continue
            if not isinstance(m.get("model"), str) or not m["model"].strip():
                continue
            chave = m.get("id") or f"sem-id-{n}"
            recusa = m.get("stop_reason") == "refusal"
            # a mesma mensagem ocupa várias linhas; a recusa pode vir só na última
            yield {"repetida": chave in vistos, "id": chave, "modelo": m["model"], "recusa": recusa,
                   "esforco": j.get("effort") or "não informado"}
            vistos.add(chave)


def medir_arquivo(caminho, modelo):
    esforco, trocou, do_modelo, recusadas, anterior = collections.Counter(), collections.Counter(), set(), set(), None
    for x in ler_arquivo(caminho):
        if x["modelo"] == "<synthetic>":
            continue
        if x["modelo"] == modelo and x["recusa"]:
            recusadas.add(x["id"])
        if x["repetida"]:
            continue
        if x["modelo"] == modelo:
            do_modelo.add(x["id"])
            esforco[x["esforco"]] += 1
        elif anterior == modelo:
            trocou[x["modelo"]] += 1
        anterior = x["modelo"]
    return len(do_modelo), len(recusadas), trocou, esforco


def medir(arquivos, modelo):
    """Um arquivo só entra na soma depois de lido até o fim; o que falhou aparece em arquivos_com_erro."""
    r = {"modelo": modelo, "arquivos_com_o_modelo": 0, "arquivos_com_erro": 0, "respostas": 0,
         "trocas_no_meio": 0, "recusas": 0}
    trocou, esforco = collections.Counter(), collections.Counter()
    for caminho in arquivos:
        try:
            n, recusas, t, e = medir_arquivo(caminho, modelo)
        except OSError:
            r["arquivos_com_erro"] += 1
            continue
        r["arquivos_com_o_modelo"] += n > 0
        r["respostas"] += n
        r["recusas"] += recusas
        r["trocas_no_meio"] += sum(t.values())
        trocou += t
        esforco += e
    return {**r, "trocou_para": dict(trocou), "esforco": dict(esforco)}


def achar(raizes, dias):
    limite, vistos = time.time() - dias * 86400, set()
    for raiz in raizes:
        for c in glob.glob(os.path.join(raiz, "**", "*.jsonl"), recursive=True):
            real = os.path.realpath(c)
            try:
                if real in vistos or os.path.getmtime(real) < limite:
                    continue
            except OSError:
                continue
            vistos.add(real)
            yield real


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dias", type=float, default=3, help="arquivos alterados nos últimos N dias")
    ap.add_argument("--modelo", default="claude-opus-5-6")
    ap.add_argument("--raiz", action="append", help="pasta de registros (padrão: ~/.claude*/projects)")
    a = ap.parse_args()
    raizes = a.raiz or glob.glob(os.path.expanduser("~/.claude*/projects"))
    print(json.dumps(medir(achar(raizes, a.dias), a.modelo), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
