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

  /* ---------- formatação pt-BR */
  function num(v, c) {
    if (v === null || v === undefined || isNaN(v)) return "—";
    var s = Math.abs(v).toLocaleString("pt-BR", { minimumFractionDigits: c, maximumFractionDigits: c });
    return (v < 0 && Number(s.replace(/\./g, "").replace(",", ".")) !== 0 ? "−" : "") + s;
  }
  function fmt(v, un) {
    if (v === null || v === undefined) return "—";
    if (un === "%") return num(v * 100, 1) + "%";
    if (un === "x") return num(v, 2) + "x";
    if (un === "dias") return num(v, 0);
    if (un === "R$ mil") return "R$ " + num(v / 1000, 1) + " mi";
    if (un === "R$") return "R$ " + num(v, 2);
    return num(v, 2);
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- abas Anual / Trimestral / LTM */
  var abas = raiz.querySelectorAll("[data-visao]");
  abas.forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.getAttribute("data-visao");
      abas.forEach(function (o) { o.setAttribute("aria-selected", o === b ? "true" : "false"); });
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

  /* ---------- trilha de auditoria */
  var painel = document.getElementById("trilha"), corpo = document.getElementById("trilha-corpo");
  var NOMES_PER = { saldo: "Saldo em", anual: "Exercício", trimestre: "Trimestre", ltm: "12 meses até" };
  function dataBr(iso) { return iso.slice(8, 10) + "/" + iso.slice(5, 7) + "/" + iso.slice(0, 4); }
  function rotuloPer(chave) {
    var p = chave.split(":");
    return (NOMES_PER[p[0]] || p[0]) + " " + (p[0] === "saldo" ? dataBr(p[1]) : p[1]);
  }
  function trilhaLinha(chave, lid) {
    var x = (dados.periodos[chave] || {})[lid];
    if (!x) return "<p>Valor não disponível.</p>";
    var h = '<p class="trilha-valor">' + esc(rotuloPer(chave)) + ": <strong>R$ " + num(x.v, 0) + " mil</strong></p>";
    h += '<p class="trilha-regra"><strong>Regra:</strong> ' + esc(x.r) + "</p>";
    if (x.o && x.o.length) {
      h += '<table class="tabela trilha-tab"><thead><tr><th>Op.</th><th>Documento · conta CVM</th><th class="n">Valor na CVM</th></tr></thead><tbody>';
      var soma = 0;
      x.o.forEach(function (o) {
        soma += o[6] * o[5];
        h += "<tr><td>" + (o[6] > 0 ? "+" : "−") + "</td><td>" + esc(o[0]) + " · " + esc(o[1]) + " " + esc(o[2]) +
          "<br><strong>" + esc(o[3]) + "</strong> " + esc(o[4]) + (o[8] ? " · coluna " + esc(o[8]) : "") +
          (o[7] ? ' · <a href="' + esc(o[7].replace("http://", "https://")) + '" rel="noopener">documento</a>' : "") +
          '</td><td class="n">' + num(o[5], 0) + "</td></tr>";
      });
      h += '</tbody><tfoot><tr><td></td><td>Resultado (confere com o valor exibido)</td><td class="n">' + num(soma, 0) + "</td></tr></tfoot></table>";
      h += '<p class="nota">Valores da CVM em R$ mil. "−" indica que a conta entra subtraindo (ex.: acumulado do trimestre anterior, ou sinal invertido de custos e saídas de caixa).</p>';
    } else {
      h += '<p class="nota">Sem contas de origem (valor ausente ou zero).</p>';
    }
    return h;
  }
  function trilhaInd(rot, iid) {
    var blk = dados.indicadores[rot]; var r = blk && blk.v[iid]; var d = DEF[iid] || {};
    if (!r) return "<p>Não calculado.</p>";
    var h = '<p class="trilha-valor">' + esc(d.nome) + " · " + esc(rot) + ": <strong>" + fmt(r[0], d.un) + (r[1] ? " ‡" : "") + "</strong></p>";
    h += '<p class="formula">' + esc(d.formula) + "</p>";
    var ins = r[2] || {};
    var ks = Object.keys(ins);
    if (ks.length) {
      h += '<table class="tabela trilha-tab"><thead><tr><th>Insumo</th><th class="n">Valor</th></tr></thead><tbody>';
      ks.forEach(function (k) {
        var v = ins[k];
        h += "<tr><td>" + esc(k) + '</td><td class="n">' + (typeof v === "number" ? num(v, Math.abs(v) < 10 ? 4 : 0) : esc(v == null ? "—" : v)) + "</td></tr>";
      });
      h += "</tbody></table>";
      if (blk.base && blk.base !== rot) h += '<p class="nota">Dados contábeis: ' + esc(blk.base) + ".</p>";
    }
    if (r[3]) h += '<p class="nota"><strong>Observações:</strong> ' + esc(r[3]) + "</p>";
    if (d.obs) h += '<p class="nota"><strong>Metodologia:</strong> ' + esc(d.obs) + "</p>";
    h += '<p class="nota">Valores monetários dos insumos em R$ mil. Para ver as contas de origem de um insumo, clique na linha correspondente nas demonstrações.</p>';
    return h;
  }
  var origem = null;
  function abrir(btn) {
    var k = btn.getAttribute("data-k"), p = k.split("|");
    origem = btn;
    comDados(function () {
      corpo.innerHTML = p[0].indexOf(":") > 0 ? trilhaLinha(p[0], p[1]) : trilhaInd(p[0], p[1]);
      painel.hidden = false;
      painel.querySelector("[data-fechar-trilha]").focus();
    });
  }
  function fechar() { painel.hidden = true; if (origem) origem.focus(); }
  raiz.addEventListener("click", function (e) {
    var b = e.target.closest(".valor-trilha"); if (b) abrir(b);
  });
  painel.querySelector("[data-fechar-trilha]").addEventListener("click", fechar);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !painel.hidden) fechar(); });

  /* ---------- exportação CSV da tabela visível (abre no Excel em pt-BR) */
  raiz.querySelectorAll("[data-csv]").forEach(function (b) {
    b.addEventListener("click", function () {
      var fig = b.closest("figure");
      var t = Array.prototype.filter.call(fig.querySelectorAll("[data-visao-painel]"), function (p) { return !p.hidden; })[0];
      t = t && t.querySelector("table"); if (!t) return;
      var linhas = [];
      t.querySelectorAll("tr").forEach(function (tr) {
        var cs = [];
        tr.querySelectorAll("th, td").forEach(function (c) { if (!c.hidden) cs.push('"' + c.textContent.trim().replace(/"/g, '""') + '"'); });
        linhas.push(cs.join(";"));
      });
      var nome = (fig.querySelector("figcaption").firstChild.textContent || "tabela").trim().toLowerCase().replace(/[^a-z0-9]+/gi, "-");
      var blob = new Blob(["﻿" + linhas.join("\r\n")], { type: "text/csv;charset=utf-8" });
      var a = document.createElement("a"); a.href = URL.createObjectURL(blob);
      a.download = document.querySelector(".ticker-g").textContent.trim() + "_" + nome + ".csv";
      document.body.appendChild(a); a.click(); a.remove();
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
  function desenhar() {
    if (!gEl || !dados) return;
    var tipo = st.value, a = serie(s1.value, tipo), b = s2.value ? serie(s2.value, tipo) : null;
    var W = 900, H = 340, ml = 64, mr = b ? 64 : 20, mt = 20, mb = 44, pw = W - ml - mr, ph = H - mt - mb;
    var n = a.pts.length; if (!n) return;
    function esc_(ser) {
      var vs = ser.pts.map(function (p) { return p.v; }).filter(function (v) { return v !== null; });
      if (!vs.length) return null;
      var lo = Math.min(0, Math.min.apply(null, vs)), hi = Math.max(0, Math.max.apply(null, vs));
      if (hi === lo) hi = lo + 1;
      var pad = (hi - lo) * 0.08; return { lo: lo - (lo < 0 ? pad : 0), hi: hi + pad };
    }
    var ea = esc_(a), eb = b ? esc_(b) : null;
    if (!ea) { gEl.innerHTML = '<p class="nota">Sem valores para este indicador neste tipo de período.</p>'; return; }
    function x(i) { return ml + (n === 1 ? pw / 2 : i * pw / (n - 1)); }
    function y(v, e) { return mt + ph - (v - e.lo) / (e.hi - e.lo) * ph; }
    var p = ['<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(a.nome + (b ? " e " + b.nome : "")) + '" class="graf-svg">'];
    for (var t = 0; t <= 4; t++) {
      var v = ea.lo + (ea.hi - ea.lo) * t / 4, yy = y(v, ea);
      p.push('<line x1="' + ml + '" x2="' + (W - mr) + '" y1="' + yy + '" y2="' + yy + '" class="grade"/>');
      p.push('<text x="' + (ml - 8) + '" y="' + (yy + 4) + '" text-anchor="end" class="eixo">' + rotEixo(v, a.un) + "</text>");
      if (eb) { var v2 = eb.lo + (eb.hi - eb.lo) * t / 4; p.push('<text x="' + (W - mr + 8) + '" y="' + (yy + 4) + '" class="eixo eixo-2">' + rotEixo(v2, b.un) + "</text>"); }
    }
    if (ea.lo < 0) p.push('<line x1="' + ml + '" x2="' + (W - mr) + '" y1="' + y(0, ea) + '" y2="' + y(0, ea) + '" class="zero"/>');
    var passo = Math.ceil(n / 12);
    a.pts.forEach(function (pt, i) { if (i % passo === 0 || i === n - 1) p.push('<text x="' + x(i) + '" y="' + (H - mb + 18) + '" text-anchor="middle" class="eixo">' + esc(pt.r) + "</text>"); });
    var barras = a.un === "R$ mi";
    if (barras) {
      var bw = Math.max(Math.min(pw / n * 0.6, 46), 3);
      a.pts.forEach(function (pt, i) {
        if (pt.v === null) return;
        var y0 = y(0, ea), y1 = y(pt.v, ea);
        p.push('<rect x="' + (x(i) - bw / 2) + '" y="' + Math.min(y0, y1) + '" width="' + bw + '" height="' + Math.max(Math.abs(y1 - y0), 1) + '" class="' + (pt.v < 0 ? "barra-neg" : "barra") + '"><title>' + esc(pt.r) + ": " + fmt(pt.v * 1000, "R$ mil") + "</title></rect>");
      });
    }
    function linha(ser, e, cls) {
      var d = "", ok = false;
      ser.pts.forEach(function (pt, i) { if (pt.v === null) { ok = false; return; } d += (ok ? " L" : " M") + x(i) + "," + y(pt.v, e); ok = true; });
      p.push('<path d="' + d + '" class="' + cls + '"/>');
      ser.pts.forEach(function (pt, i) {
        if (pt.v === null) return;
        p.push('<circle cx="' + x(i) + '" cy="' + y(pt.v, e) + '" r="4" class="' + cls + '-p"><title>' + esc(ser.nome + " · " + pt.r + ": " + (ser.un === "R$ mi" ? fmt(pt.v * 1000, "R$ mil") : fmt(pt.v, ser.un))) + "</title></circle>");
      });
    }
    if (!barras) linha(a, ea, "serie-1");
    if (b && eb) linha(b, eb, "serie-2");
    p.push("</svg>");
    var leg = '<p class="graf-legenda"><span class="lg lg-1"></span>' + esc(a.nome) + (a.un === "R$ mi" ? " (R$ milhões)" : "") + " · eixo esquerdo" +
      (b ? ' &nbsp; <span class="lg lg-2"></span>' + esc(b.nome) + " · eixo direito" : "") + "</p>";
    gEl.innerHTML = leg + p.join("");
    raiz.querySelector("[data-graf-titulo]").textContent = a.nome + (b ? " × " + b.nome : "") + " — " + st.options[st.selectedIndex].text;
    var faltam = a.pts.filter(function (q) { return q.v === null; }).length;
    raiz.querySelector("[data-graf-nota]").textContent = (faltam ? faltam + " período(s) sem valor (não aplicável ou não calculável). " : "") +
      "Passe o mouse sobre os pontos para ver os valores; a origem de cada número está nas tabelas.";
  }
  [s1, s2, st].forEach(function (s) { if (s) s.addEventListener("change", desenhar); });
  comDados(desenhar);
})();
