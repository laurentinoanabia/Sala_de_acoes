/* Base fundamentalista: abas de período, filtro de ano, trilha de auditoria, CSV e gráficos.
   Lê dados/base/<TICKER>.json (o mesmo arquivo gerado a partir da CVM). */
(function () {
  "use strict";
  var raiz = document.querySelector(".base-empresa");
  if (!raiz) return;
  var DEF = {}; (window.BASE_DEF || []).forEach(function (d) { DEF[d.id] = d; });
  var dados = null, esperando = [];
  fetch(raiz.getAttribute("data-json")).then(function (r) { return r.json(); }).then(function (j) {
    dados = j; esperando.forEach(function (f) { f(); }); esperando = [];
  }).catch(function () {
    var g = document.querySelector("[data-grafico]");
    if (g) g.innerHTML = '<p class="nota">Não foi possível carregar os dados (abra pelo site publicado ou por um servidor local).</p>';
  });
  function comDados(f) { if (dados) f(); else esperando.push(f); }

  var num = PQ.num, fmt = PQ.fmt, esc = PQ.esc;

  /* ---------- abas Anual / Trimestral / LTM */
  var abas = raiz.querySelectorAll("[data-visao]");
  abas.forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-visao");
      abas.forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); });
      raiz.querySelectorAll("[data-visao-painel]").forEach(function (p) { p.hidden = p.getAttribute("data-visao-painel") !== v; });
    });
  });
  /* ---------- filtro de ano (esconde colunas) */
  var selAno = raiz.querySelector("[data-filtro-ano]");
  if (selAno) selAno.addEventListener("change", function () {
    var a = selAno.value;
    raiz.querySelectorAll("th[data-ano], td[data-ano]").forEach(function (c) {
      var x = c.getAttribute("data-ano");
      c.hidden = !!a && x !== a && x !== "atual";
    });
  });

  /* ---------- origem de cada valor */
  var abrir = PQ.painelOrigem();
  raiz.addEventListener("click", function (e) {
    var b = e.target.closest(".valor-trilha"); if (!b) return;
    var p = b.getAttribute("data-k").split("|"), d = DEF[p[1]] || {}, tr = b.closest("tr"), nome = tr && tr.querySelector("th") ? tr.querySelector("th").textContent : "";
    comDados(function () {
      abrir(p[0].indexOf(":") > 0 ? PQ.origemLinha(dados, p[0], p[1], nome) : PQ.origemInd(dados, p[0], p[1], { n: d.nome, un: d.un, f: d.formula, o: d.obs }), b);
    });
  });

  /* ---------- exportação CSV da tabela visível (abre no Excel em pt-BR) */
  raiz.querySelectorAll("[data-csv]").forEach(function (b) {
    b.addEventListener("click", function () {
      var fig = b.closest("figure");
      var t = Array.prototype.filter.call(fig.querySelectorAll("[data-visao-painel]"), function (p) { return !p.hidden; })[0];
      t = t && t.querySelector("table"); if (!t) return;
      var linhas = [];
      t.querySelectorAll("tr").forEach(function (tr) {
        var cs = [];
        tr.querySelectorAll("th, td").forEach(function (c) { if (!c.hidden) cs.push(c.textContent.trim()); });
        linhas.push(cs);
      });
      var nome = (fig.querySelector("figcaption").firstChild.textContent || "tabela").trim().toLowerCase().replace(/[^a-z0-9]+/gi, "-");
      PQ.csv(document.querySelector(".ticker-g").textContent.trim() + "_" + nome + ".csv", linhas);
    });
  });

  /* ---------- gráficos */
  var gEl = raiz.querySelector("[data-grafico]");
  var s1 = raiz.querySelector("[data-graf-serie]"), s2 = raiz.querySelector("[data-graf-serie2]"), st = raiz.querySelector("[data-graf-tipo]");
  var NOMES_LINHA = {};
  if (s1) s1.querySelectorAll("option[value^='l:']").forEach(function (o) { NOMES_LINHA[o.value.slice(2)] = o.textContent; });
  function serie(cod, tipo) {
    var pts = [], k = cod.slice(2);
    var rots = tipo === "anual" ? dados.anos.map(String) : tipo === "ltm" ? dados.ltm : dados.trimestres;
    rots.forEach(function (r) {
      var v = null;
      if (cod[0] === "i") {
        var rot = tipo === "ltm" ? "LTM " + r : r;
        var b = dados.indicadores[rot]; v = b && b.v[k] ? b.v[k][0] : null;
      } else {
        var ch = (tipo === "anual" ? "anual:" : tipo === "ltm" ? "ltm:" : "trimestre:") + r;
        var x = (dados.periodos[ch] || {})[k];
        if (!x) { var fim = tipo === "anual" ? r + "-12-31" : dados.trimestres_fim[r]; x = (dados.periodos["saldo:" + fim] || {})[k]; }
        v = x ? x.v : null;
      }
      pts.push({ r: tipo === "ltm" ? r : r, v: v });
    });
    var un = cod[0] === "i" ? (DEF[k] || {}).un : "R$ mi";
    if (cod[0] === "l") pts.forEach(function (p) { if (p.v !== null) p.v = p.v / 1000; });
    return { nome: cod[0] === "i" ? (DEF[k] || {}).nome : NOMES_LINHA[k], un: un, pts: pts };
  }
  function rotEixo(v, un) {
    if (un === "%") return num(v * 100, 0) + "%";
    if (un === "x") return num(v, 1) + "x";
    if (un === "R$ mi" || un === "R$ mil") return num(un === "R$ mil" ? v / 1000 : v, 0);
    return num(v, 1);
  }
  /* duas medidas = dois gráficos, um embaixo do outro, com o mesmo eixo de tempo */
  function desenhar() {
    if (!gEl || !dados) return;
    var tipo = st.value, a = serie(s1.value, tipo), b = s2.value ? serie(s2.value, tipo) : null;
    gEl.innerHTML = "";
    [a, b].filter(Boolean).forEach(function (s, i) {
      var t = document.createElement("p"), d = document.createElement("div");
      t.className = "graf-t"; t.textContent = s.nome + (s.un === "R$ mi" ? " (R$ milhões)" : ""); gEl.appendChild(t); gEl.appendChild(d);
      PQ.grafico(d, {
        cats: s.pts.map(function (p) { return p.r; }), tipo: s.un === "R$ mi" ? "barra" : "linha", h: 240, alt: s.nome,
        series: [{ n: s.nome, c: PQ.CORES[i], v: s.pts.map(function (p) { return p.v; }) }],
        eixo: function (v) { return rotEixo(v, s.un); }, valor: function (v) { return s.un === "R$ mi" ? fmt(v * 1000, "R$ mil") : fmt(v, s.un); }
      });
    });
    raiz.querySelector("[data-graf-titulo]").textContent = a.nome + (b ? " e " + b.nome : "") + ", " + st.options[st.selectedIndex].text.toLowerCase();
    var faltam = a.pts.filter(function (q) { return q.v === null; }).length;
    raiz.querySelector("[data-graf-nota]").textContent = (faltam ? faltam + " período(s) sem valor (não aplicável ou não calculável). " : "") + "A origem de cada número está nas tabelas.";
  }
  [s1, s2, st].forEach(function (s) { if (s) s.addEventListener("change", desenhar); });
  comDados(desenhar);
})();
