"""Leitura dos arquivos brutos da CVM (já filtrados pelo coletar.py) de UMA empresa.

Regras aplicadas na leitura (documentadas em docs/base-fundamentalista.md):
  * Só a versão mais recente de cada documento (maior VERSAO por CNPJ e DT_REFER). As versões
    anteriores ficam listadas como reapresentações em `documentos()`.
  * Valores em R$ mil. Se ESCALA_MOEDA for UNIDADE, divide por 1.000 (e registra).
  * Demonstração consolidada (con) por padrão; a individual (ind) é lida para comparação.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from .comum import BRUTOS, RAIZ

DEMONS = {"BPA": "Balanço Patrimonial Ativo", "BPP": "Balanço Patrimonial Passivo",
          "DRE": "Demonstração do Resultado", "DFC_MI": "Demonstração dos Fluxos de Caixa (método indireto)",
          "DFC_MD": "Demonstração dos Fluxos de Caixa (método direto)", "DVA": "Demonstração do Valor Adicionado",
          "DMPL": "Demonstração das Mutações do Patrimônio Líquido"}


@dataclass
class Documento:
    tipo: str            # DFP ou ITR
    dt_refer: str        # data de referência (fim do período)
    versao: int
    id_doc: str
    dt_receb: str
    link: str
    versoes: list = field(default_factory=list)   # [(versao, id_doc, dt_receb, link)]

    @property
    def rotulo(self) -> str:
        return f"{self.tipo} {self.dt_refer[8:10]}/{self.dt_refer[5:7]}/{self.dt_refer[:4]} v{self.versao}"


@dataclass
class Linha:
    cd: str
    ds: str
    valor: float
    fixa: bool
    dt_ini: str
    dt_fim: str
    ordem: str
    coluna: str
    arquivo: str


class EmpresaCVM:
    def __init__(self, cnpj: str):
        self.cnpj = cnpj
        self.docs: dict[tuple[str, str], Documento] = {}
        # (tipo, dt_refer, demonstracao, escopo) -> list[Linha]
        self.linhas: dict[tuple[str, str, str, str], list[Linha]] = defaultdict(list)
        self.acoes: dict[str, dict] = {}   # dt_refer -> composição do capital
        self.avisos: list[str] = []
        self._carregar()

    # ------------------------------------------------------------------ leitura
    def _ler(self, p: Path):
        with open(p, encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter=";"):
                if r.get("CNPJ_CIA") == self.cnpj:
                    yield r

    def _carregar(self) -> None:
        for tipo in ("dfp", "itr"):
            base = BRUTOS / tipo
            if not base.exists():
                continue
            for pasta in sorted(base.iterdir()):
                ano = pasta.name
                # índice de documentos (todas as versões)
                idx = pasta / f"{tipo}_cia_aberta_{ano}.csv"
                if idx.exists():
                    for r in self._ler(idx):
                        k = (tipo.upper(), r["DT_REFER"])
                        v = int(r["VERSAO"])
                        reg = (v, r["ID_DOC"], r["DT_RECEB"], r["LINK_DOC"])
                        d = self.docs.get(k)
                        if d is None:
                            d = self.docs[k] = Documento(tipo.upper(), r["DT_REFER"], v, *reg[1:])
                        d.versoes.append(reg)
                        if v > d.versao:
                            d.versao, d.id_doc, d.dt_receb, d.link = reg
                cap = pasta / f"{tipo}_cia_aberta_composicao_capital_{ano}.csv"
                if cap.exists():
                    for r in self._ler(cap):
                        atual = self.acoes.get(r["DT_REFER"])
                        if atual is None or int(r["VERSAO"]) >= int(atual["VERSAO"]):
                            r["_arquivo"] = str(cap.relative_to(RAIZ))
                            self.acoes[r["DT_REFER"]] = r
                for dem in DEMONS:
                    for esc in ("con", "ind"):
                        p = pasta / f"{tipo}_cia_aberta_{dem}_{esc}_{ano}.csv"
                        if not p.exists():
                            continue
                        brutas = list(self._ler(p))
                        if not brutas:
                            continue
                        maxv = defaultdict(int)
                        for r in brutas:
                            maxv[r["DT_REFER"]] = max(maxv[r["DT_REFER"]], int(r["VERSAO"]))
                        rel = str(p.relative_to(RAIZ))
                        for r in brutas:
                            if int(r["VERSAO"]) != maxv[r["DT_REFER"]]:
                                continue
                            v = float(r["VL_CONTA"])
                            if r.get("ESCALA_MOEDA", "MIL").upper() == "UNIDADE":
                                v /= 1000.0
                            self.linhas[(tipo.upper(), r["DT_REFER"], dem, esc)].append(Linha(
                                r["CD_CONTA"], r["DS_CONTA"], v, r.get("ST_CONTA_FIXA") == "S",
                                r.get("DT_INI_EXERC", ""), r["DT_FIM_EXERC"], r["ORDEM_EXERC"],
                                r.get("COLUNA_DF", ""), rel))

    # ------------------------------------------------------------------ consulta
    def escopo(self, tipo: str, dt: str, ordem: str = "ÚLTIMO") -> str:
        """'con' se o documento traz balanço consolidado com valores nessa coluna; senão 'ind'.

        Empresas sem controladas (ou antes de passar a consolidar) entregam o arquivo consolidado
        zerado ou não entregam: nesses casos vale a demonstração individual."""
        for l in self.linhas.get((tipo, dt, "BPA", "con"), []):
            if l.cd == "1" and l.ordem == ordem and l.valor != 0:
                return "con"
        return "ind"

    def doc(self, tipo: str, dt: str) -> Documento | None:
        return self.docs.get((tipo, dt))

    def contas(self, tipo: str, dt: str, dem: str, esc: str, ordem: str = "ÚLTIMO",
               dt_ini: str | None = None, coluna: str | None = None) -> list[Linha]:
        out = []
        for l in self.linhas.get((tipo, dt, dem, esc), []):
            if l.ordem != ordem:
                continue
            if dt_ini is not None and l.dt_ini and l.dt_ini != dt_ini:
                continue
            if coluna is not None and l.coluna != coluna:
                continue
            out.append(l)
        return out
