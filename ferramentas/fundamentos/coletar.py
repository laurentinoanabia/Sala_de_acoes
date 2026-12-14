"""Coleta dos dados abertos da CVM (fonte primária e obrigatória dos dados contábeis).

O que faz, em ordem:
  1. Cadastro de companhias abertas (cad_cia_aberta.csv) e Formulário Cadastral (FCA, valores
     mobiliários) -> identifica CNPJ e código CVM de cada ticker da carteira (carteira/basico.csv).
  2. DFP (anual) e ITR (trimestral) de cada ano pedido -> guarda, para cada arquivo interno do zip,
     SOMENTE as linhas das empresas do setor, sem alterar nenhum valor (UTF-8, separador ';').
  3. Manifesto: URL, tamanho, SHA-256, data de modificação no servidor e data de extração de cada zip.
     Se o SHA-256 de um zip mudar entre coletas, a mudança fica registrada em historico_coletas.csv
     (documento novo ou reapresentação) e a versão anterior dos arquivos continua no histórico do git.

Nada aqui interpreta ou corrige valores: é uma cópia fiel e filtrada dos arquivos oficiais.
"""
from __future__ import annotations

import csv
import io
import zipfile
from datetime import date
from pathlib import Path

from .comum import (BRUTOS, CVM, URL_CVM, agora_iso, baixar, carteira, escrever_csv, ler_csv,
                    ler_csv_cvm, sha256)

CAMPOS_MANIFESTO = ["arquivo", "url", "bytes", "sha256", "modificado_no_servidor", "data_extracao",
                    "arquivos_internos", "linhas_filtradas"]


def _registrar_manifesto(manifesto: dict, nome: str, url: str, conteudo: bytes, cab: dict,
                         internos: int, linhas: int, quando: str) -> None:
    novo = {"arquivo": nome, "url": url, "bytes": len(conteudo), "sha256": sha256(conteudo),
            "modificado_no_servidor": cab.get("Last-Modified", ""), "data_extracao": quando,
            "arquivos_internos": internos, "linhas_filtradas": linhas}
    antigo = manifesto.get(nome)
    if antigo is None or antigo["sha256"] != novo["sha256"]:
        hist = CVM / "historico_coletas.csv"
        existe = hist.exists()
        hist.parent.mkdir(parents=True, exist_ok=True)
        with open(hist, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["data_extracao", "arquivo", "evento", "sha256_anterior",
                                              "sha256_novo", "modificado_no_servidor"], delimiter=";")
            if not existe:
                w.writeheader()
            w.writerow({"data_extracao": quando, "arquivo": nome,
                        "evento": "primeira coleta" if antigo is None else "arquivo da CVM mudou",
                        "sha256_anterior": antigo["sha256"] if antigo else "",
                        "sha256_novo": novo["sha256"], "modificado_no_servidor": novo["modificado_no_servidor"]})
    manifesto[nome] = novo


def _ler_manifesto() -> dict:
    p = CVM / "manifesto.csv"
    return {r["arquivo"]: r for r in ler_csv(p)} if p.exists() else {}


def _salvar_manifesto(manifesto: dict) -> None:
    escrever_csv(CVM / "manifesto.csv", sorted(manifesto.values(), key=lambda r: r["arquivo"]), CAMPOS_MANIFESTO)


def _config() -> dict:
    import yaml
    from .comum import CONFIG
    p = CONFIG / "empresas.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.exists() else {}


def identificar_empresas(manifesto: dict, quando: str) -> list[dict]:
    """Liga cada ticker da carteira ao CNPJ e ao código CVM pelos arquivos oficiais da CVM."""
    tickers = [c["ticker"] for c in carteira()]
    # FCA: valores mobiliários (código de negociação -> CNPJ). Lê os 3 anos mais recentes: nem toda
    # companhia entrega o FCA no mesmo ano, e vale o registro mais recente de cada ticker.
    fca_linhas, anos_fca = [], []
    for ano in range(date.today().year, date.today().year - 3, -1):
        nome = f"fca_cia_aberta_{ano}.zip"
        url = f"{URL_CVM}/DOC/FCA/DADOS/{nome}"
        try:
            zb, cab = baixar(url)
        except Exception:  # noqa: BLE001
            continue
        z = zipfile.ZipFile(io.BytesIO(zb))
        interno = next(n for n in z.namelist() if "valor_mobiliario" in n)
        linhas = list(ler_csv_cvm(z.read(interno)))
        for r in linhas:
            r["_ano_fca"] = ano
        sel = [r for r in linhas if r.get("Codigo_Negociacao", "").strip() in tickers]
        _registrar_manifesto(manifesto, nome, url, zb, cab, 1, len(sel), quando)
        escrever_csv(BRUTOS / "fca" / str(ano) / interno, sel, list(linhas[0].keys()) if linhas else [])
        fca_linhas += linhas
        anos_fca.append(ano)
    if not fca_linhas:
        raise RuntimeError("FCA indisponível: não foi possível ligar tickers a CNPJs")

    url = f"{URL_CVM}/CAD/DADOS/cad_cia_aberta.csv"
    cb, cab = baixar(url)
    cad = list(ler_csv_cvm(cb))

    empresas = []
    for tk in tickers:
        vm = [r for r in fca_linhas if r.get("Codigo_Negociacao", "").strip() == tk]
        if vm:
            ano_tk = max(r["_ano_fca"] for r in vm)
            vm = [r for r in vm if r["_ano_fca"] == ano_tk]
        cnpjs = sorted({r["CNPJ_Companhia"] for r in vm})
        manual = (_config().get(tk) or {}).get("cnpj")
        if not cnpjs and manual:
            # ticker ausente do FCA: CNPJ informado em config/empresas.yaml, aceito só se existir no
            # cadastro oficial da CVM (o nome registrado fica no arquivo para conferência)
            if any(r["CNPJ_CIA"] == manual for r in cad):
                cnpjs, ano_tk = [manual], None
                vm = [r for r in fca_linhas if r.get("CNPJ_Companhia") == manual]
                if vm:
                    ano_tk = max(r["_ano_fca"] for r in vm)
                    vm = [r for r in vm if r["_ano_fca"] == ano_tk]
                    extra = [r for r in vm]
                    escrever_csv(BRUTOS / "fca" / f"sem_ticker_{tk}.csv", extra, list(extra[0].keys()))
        if len(cnpjs) != 1:
            empresas.append({"ticker": tk, "cnpj": "", "cd_cvm": "", "observacao":
                             f"ticker não encontrado (ou ambíguo: {cnpjs}) nos FCA {anos_fca}"})
            continue
        fca_ano = ano_tk
        origem_id = (f"CVM: FCA {fca_ano} (valor mobiliário) + cad_cia_aberta.csv" if not manual or cnpjs[0] != manual
                     else "CNPJ de config/empresas.yaml conferido no cad_cia_aberta.csv (ticker ausente do FCA)")
        cnpj = cnpjs[0]
        # o cadastro pode ter mais de um registro por CNPJ (registros cancelados antigos): preferir ATIVO
        regs = [r for r in cad if r["CNPJ_CIA"] == cnpj]
        regs.sort(key=lambda r: (r.get("SIT") != "ATIVO", r.get("DT_REG", "")))
        c = regs[0] if regs else {}
        empresas.append({
            "ticker": tk, "cnpj": cnpj, "cd_cvm": (c.get("CD_CVM") or "").lstrip("0"),
            "denominacao_social": c.get("DENOM_SOCIAL", ""), "denominacao_comercial": c.get("DENOM_COMERC", ""),
            "situacao": c.get("SIT", ""), "setor_cvm": c.get("SETOR_ATIV", ""),
            "categoria_registro": c.get("CATEG_REG", ""), "tipo_mercado": c.get("TP_MERC", ""),
            "valor_mobiliario": "; ".join(sorted({r.get("Valor_Mobiliario", "") for r in vm})),
            "composicao_unit": "; ".join(sorted({r.get("Composicao_BDR_Unit", "") for r in vm if r.get("Composicao_BDR_Unit")})),
            "fonte": origem_id,
            "data_extracao": quando, "observacao": "",
        })
    cnpjs_alvo = {e["cnpj"] for e in empresas if e["cnpj"]}
    cad_sel = [r for r in cad if r["CNPJ_CIA"] in cnpjs_alvo]
    _registrar_manifesto(manifesto, "cad_cia_aberta.csv", url, cb, cab, 1, len(cad_sel), quando)
    escrever_csv(BRUTOS / "cad" / "cad_cia_aberta.csv", cad_sel, list(cad[0].keys()))
    campos = ["ticker", "cnpj", "cd_cvm", "denominacao_social", "denominacao_comercial", "situacao",
              "setor_cvm", "categoria_registro", "tipo_mercado", "valor_mobiliario", "composicao_unit",
              "fonte", "data_extracao", "observacao"]
    escrever_csv(CVM / "empresas.csv", empresas, campos)
    return empresas


def coletar_documento(tipo: str, ano: int, cnpjs: set[str], manifesto: dict, quando: str) -> None:
    """tipo: 'dfp' ou 'itr'. Guarda cada CSV interno filtrado pelas empresas do setor."""
    nome = f"{tipo}_cia_aberta_{ano}.zip"
    url = f"{URL_CVM}/DOC/{tipo.upper()}/DADOS/{nome}"
    try:
        zb, cab = baixar(url)
    except Exception as e:  # noqa: BLE001
        print(f"  {nome}: indisponível ({e})")
        return
    z = zipfile.ZipFile(io.BytesIO(zb))
    total = 0
    for interno in z.namelist():
        leitor = ler_csv_cvm(z.read(interno))
        campos = leitor.fieldnames or []
        chave = "CNPJ_CIA" if "CNPJ_CIA" in campos else next((c for c in campos if c.upper().startswith("CNPJ")), None)
        sel = [r for r in leitor if chave and r[chave] in cnpjs]
        total += len(sel)
        escrever_csv(BRUTOS / tipo / str(ano) / interno, sel, campos)
    _registrar_manifesto(manifesto, nome, url, zb, cab, len(z.namelist()), total, quando)
    print(f"  {nome}: {len(z.namelist())} arquivos, {total} linhas das empresas do setor")


def main(anos_dfp: list[int], anos_itr: list[int]) -> None:
    quando = agora_iso()
    manifesto = _ler_manifesto()
    print("Identificando empresas (FCA + cadastro CVM)...")
    empresas = identificar_empresas(manifesto, quando)
    for e in empresas:
        print(f"  {e['ticker']:7} {e['cnpj']:20} CVM {e.get('cd_cvm', ''):6} {e.get('denominacao_social', '')} {e['observacao']}")
    cnpjs = {e["cnpj"] for e in empresas if e["cnpj"]}
    for ano in anos_dfp:
        coletar_documento("dfp", ano, cnpjs, manifesto, quando)
    for ano in anos_itr:
        coletar_documento("itr", ano, cnpjs, manifesto, quando)
    _salvar_manifesto(manifesto)
    (CVM / "ultima_coleta.txt").write_text(quando + "\n", encoding="utf-8")
