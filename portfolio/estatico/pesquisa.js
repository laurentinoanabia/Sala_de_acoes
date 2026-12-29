/* Análise Fundamentalista: gráficos, abas, comparativo, explorador da base e origem dos valores.
   Sem dependências. Os dados vêm de <script type="application/json"> na página ou de dados/base/<TICKER>.json. */
window.PQ = (function () {
  "use strict";
  var CORES = ["#8E2F50", "#1F78A8", "#C07A12", "#2E8B62", "#7D63C9"];

  /* ---------- formatos pt-BR */
  function num(v, c) {
    if (v === null || v === undefined || isNaN(v)) return "—";
    var s = Math.abs(v).toLocaleString("pt-BR", { minimumFractionDigits: c, maximumFractionDigits: c });
    return (v < 0 && /[1-9]/.test(s) ? "−" : "") + s;
  }
  function fmt(v, un) {
    if (v === null || v === undefined) return "—";
    if (un === "%") return num(v * 100, 1) + "%";
    if (un === "x") return num(v, 2) + "x";
    if (un === "dias") return num(v, 0) + " dias";
    if (un === "R$ mil") return Math.abs(v) >= 1e6 ? "R$ " + num(v / 1e6, 2) + " bi" : "R$ " + num(v / 1000, 1) + " mi";
    if (un === "R$") return "R$ " + num(v, 2);
    return num(v, 2);
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function norm(s) { return String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function dataBr(iso) { return iso.slice(8, 10) + "/" + iso.slice(5, 7) + "/" + iso.slice(0, 4); }
  function json(id) { var e = document.getElementById(id); return e ? JSON.parse(e.textContent) : null; }
  function baixarCsv(nome, linhas) {
    var txt = linhas.map(function (l) { return l.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(";"); }).join("\r\n");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["\ufeff" + txt], { type: "text/csv;charset=utf-8" }));
    a.download = nome; document.body.appendChild(a); a.click(); a.remove();
  }

  /* ---------- gráfico (barras ou linhas, um eixo)
     o = { cats, series: [{n, v, c}], tipo: "barra"|"linha", eixo: fn, valor: fn, alt, h } */
  function passos(lo, hi) {
    var bruto = (hi - lo) / 4 || 1, m = Math.pow(10, Math.floor(Math.log10(bruto))), r = bruto / m;
    var p = (r <= 1 ? 1 : r <= 2 ? 2 : r <= 2.5 ? 2.5 : r <= 5 ? 5 : 10) * m, out = [];
    for (var v = Math.floor(lo / p + 1e-9) * p; v < hi + p * 0.999; v += p) out.push(Math.abs(v) < p / 1e6 ? 0 : v);
    return out;
  }
  function grafico(el, o) {
    el._o = o;
    if (!el._obs && window.ResizeObserver) {
      el._obs = new ResizeObserver(function () { if (el.clientWidth && Math.abs(el.clientWidth - (el._w || 0)) > 4) desenhar(el); });
      el._obs.observe(el);
    }
    desenhar(el);
  }
  function desenhar(el) {
    var o = el._o, W = el._w = el.clientWidth || 560, H = o.h || 250, n = o.cats.length;
    var todos = []; o.series.forEach(function (s) { s.v.forEach(function (v) { if (v !== null && v !== undefined) todos.push(v); }); });
    el.innerHTML = ""; el.classList.add("pq-graf");
    if (!todos.length) { el.innerHTML = '<p class="semdado">Sem valores neste tipo de período.</p>'; return; }
    var lo = Math.min.apply(null, todos), hi = Math.max.apply(null, todos);
    if (o.tipo === "barra" || lo > 0 && lo < hi * 0.6) lo = Math.min(0, lo);
    if (o.tipo === "barra") hi = Math.max(0, hi);
    if (hi === lo) hi = lo + (Math.abs(lo) || 1) * 0.2;
    var tk = passos(lo, hi); lo = tk[0]; hi = tk[tk.length - 1];
    var maior = Math.max.apply(null, tk.map(function (t) { return o.eixo(t).length; }));
    var ml = 10 + maior * 7, mr = 10, mt = 18, mb = 26, pw = W - ml - mr, ph = H - mt - mb;
    var banda = pw / n;
    function x(i) { return ml + banda * (i + 0.5); }
    function y(v) { return mt + ph - (v - lo) / (hi - lo) * ph; }
    var p = ['<svg viewBox="0 0 ' + W + " " + H + '" width="' + W + '" height="' + H + '" role="img" tabindex="0" aria-label="' + esc(o.alt) + '. Use as setas para ler cada período.">'];
    tk.forEach(function (t) {
      p.push('<line x1="' + ml + '" x2="' + (W - mr) + '" y1="' + y(t) + '" y2="' + y(t) + '" class="' + (t === 0 ? "g0" : "g") + '"/>');
      p.push('<text x="' + (ml - 8) + '" y="' + (y(t) + 4) + '" text-anchor="end">' + esc(o.eixo(t)) + "</text>");
    });
    var cada = Math.ceil(n * 40 / pw);
    o.cats.forEach(function (c, i) { if ((n - 1 - i) % cada === 0) p.push('<text x="' + x(i) + '" y="' + (H - 7) + '" text-anchor="middle">' + esc(String(c).replace(/^Atual.*/, "Atual")) + "</text>"); });
    p.push('<rect class="faixa" y="' + mt + '" height="' + ph + '" width="' + banda + '" x="0" visibility="hidden"/>');
    if (o.tipo === "barra") {
      var k = o.series.length, bw = Math.max(2, Math.min(24, (banda * 0.72 - 2 * (k - 1)) / k));
      o.series.forEach(function (s, j) {
        s.v.forEach(function (v, i) {
          if (v === null || v === undefined) return;
          var bx = x(i) - (k * bw + (k - 1) * 2) / 2 + j * (bw + 2), y0 = y(0), y1 = y(v), r = Math.min(4, bw / 2, Math.abs(y1 - y0)), d = v >= 0 ? 1 : -1;
          p.push('<path fill="' + s.c + '" d="M' + bx + "," + y0 + "V" + (y1 + d * r) + "Q" + bx + "," + y1 + " " + (bx + r) + "," + y1 + "H" + (bx + bw - r) + "Q" + (bx + bw) + "," + y1 + " " + (bx + bw) + "," + (y1 + d * r) + "V" + y0 + 'Z"/>');
          if (k === 1 && n <= 6) p.push('<text class="rot" x="' + x(i) + '" y="' + (v >= 0 ? y1 - 5 : y1 + 14) + '" text-anchor="middle">' + esc(o.valor(v)) + "</text>");
        });
      });
    } else {
      o.series.forEach(function (s) {
        var d = "", on = false;
        s.v.forEach(function (v, i) { if (v === null || v === undefined) { on = false; return; } d += (on ? "L" : "M") + x(i) + "," + y(v); on = true; });
        p.push('<path d="' + d + '" fill="none" stroke="' + s.c + '" stroke-width="2" stroke-linejoin="round"/>');
        s.v.forEach(function (v, i) { if (v !== null && v !== undefined) p.push('<circle cx="' + x(i) + '" cy="' + y(v) + '" r="4" fill="' + s.c + '" class="pt"/>'); });
      });
    }
    p.push("</svg>");
    if (o.series.length > 1) p.unshift('<ul class="leg">' + o.series.map(function (s) { return '<li><i style="background:' + s.c + '"></i>' + esc(s.n) + "</li>"; }).join("") + "</ul>");
    el.innerHTML = p.join("") + '<div class="dica" role="status" hidden></div>';
    var svg = el.querySelector("svg"), dica = el.querySelector(".dica"), faixa = el.querySelector(".faixa"), at = -1;
    function mostrar(i) {
      at = i; faixa.setAttribute("x", x(i) - banda / 2); faixa.setAttribute("visibility", "visible");
      dica.innerHTML = "<strong>" + esc(o.cats[i]) + "</strong>" + o.series.map(function (s) {
        return '<span><i style="background:' + s.c + '"></i>' + (o.series.length > 1 ? esc(s.n) + " " : "") + "<b>" + esc(s.v[i] === null || s.v[i] === undefined ? "sem valor" : o.valor(s.v[i])) + "</b></span>";
      }).join("");
      dica.hidden = false;
      dica.style.left = Math.max(0, Math.min(W - dica.offsetWidth, x(i) - dica.offsetWidth / 2)) + "px";
      dica.style.top = (svg.offsetTop + mt - 8) + "px";
      dica.style.transform = "translateY(-100%)";
    }
    function sair() { at = -1; dica.hidden = true; faixa.setAttribute("visibility", "hidden"); }
    function pos(e) { var i = Math.floor((e.clientX - svg.getBoundingClientRect().left - ml) / banda); if (i >= 0 && i < n) mostrar(i); }
    svg.addEventListener("pointermove", pos); svg.addEventListener("pointerdown", pos);
    svg.addEventListener("pointerleave", sair); svg.addEventListener("blur", sair);
    svg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); mostrar(at < 0 ? n - 1 : Math.max(0, Math.min(n - 1, at + (e.key === "ArrowRight" ? 1 : -1)))); }
      else if (e.key === "Escape") sair();
    });
  }

  /* ---------- origem de um valor (usada pelo explorador e pela página de cada empresa na base) */
  var PER = { saldo: "Saldo em", anual: "Exercício de", trimestre: "Trimestre isolado", ltm: "12 meses até o" };
  var DEM = { DRE: "Demonstração do Resultado", BPA: "Balanço, Ativo", BPP: "Balanço, Passivo", DVA: "Demonstração do Valor Adicionado", DFC_MI: "Demonstração dos Fluxos de Caixa, método indireto", DFC_MD: "Demonstração dos Fluxos de Caixa, método direto" };
  function periodo(chave) { var p = chave.split(":"); return (PER[p[0]] || p[0]) + " " + (p[0] === "saldo" ? dataBr(p[1]) : p[1]); }
  function origemLinha(dados, chave, lid, nome) {
    var x = (dados.periodos[chave] || {})[lid];
    if (!x || x.v === null) return "<p>Valor não disponível neste período.</p>";
    var esc_ = {}; (x.o || []).forEach(function (o) { esc_[o[2]] = 1; });
    var escopo = esc_.con && esc_.ind ? "consolidado e individual (misto)" : esc_.ind ? "individual (controladora)" : esc_.con ? "consolidado" : "não informado";
    var h = '<p class="trilha-valor">' + (nome ? esc(nome) + "<br>" : "") + "<strong>R$ " + num(x.v, 0) + " mil</strong></p>" +
      '<dl class="trilha-dl"><div><dt>Período</dt><dd>' + esc(periodo(chave)) + "</dd></div><div><dt>Unidade</dt><dd>R$ mil, como na CVM</dd></div><div><dt>Demonstração</dt><dd>" + escopo + "</dd></div><div><dt>Regra</dt><dd>" + esc(x.r) + "</dd></div></dl>";
    if (!x.o || !x.o.length) return h + '<p class="nota">Sem contas de origem (valor ausente ou zero).</p>';
    var soma = 0;
    h += '<div class="tabela-rolagem"><table class="tabela trilha-tab"><thead><tr><th></th><th>Conta e documento</th><th class="n">Valor na CVM</th></tr></thead><tbody>';
    x.o.forEach(function (o) {
      soma += o[6] * o[5];
      h += "<tr><td>" + (o[6] > 0 ? "+" : "−") + "</td><td><strong>" + esc(o[3]) + "</strong> " + esc(o[4]) + "<br><small>" + esc(DEM[o[1]] || o[1]) + ", " + esc(o[2] === "ind" ? "individual" : "consolidado") + (o[8] ? ", coluna " + esc(o[8]) : "") + "</small><small>" +
        (o[7] ? '<a href="' + esc(o[7].replace("http://", "https://")) + '" rel="noopener">' + esc(o[0]) + "</a>" : esc(o[0])) + '</small></td><td class="n">' + num(o[5], 0) + "</td></tr>";
    });
    return h + '</tbody><tfoot><tr><td></td><td>Resultado</td><td class="n">' + num(soma, 0) + '</td></tr></tfoot></table></div><p class="nota">"−" indica que a conta entra subtraindo, como o acumulado do trimestre anterior ou o sinal invertido de custos.</p>';
  }
  function origemInd(dados, rot, iid, def) {
    var blk = dados.indicadores[rot], r = blk && blk.v[iid], d = def || {};
    if (!r) return "<p>Não calculado neste período.</p>";
    var h = '<p class="trilha-valor">' + esc(d.n) + "<br><strong>" + fmt(r[0], d.un) + (r[1] ? " ‡" : "") + "</strong></p>" +
      '<dl class="trilha-dl"><div><dt>Período</dt><dd>' + esc(rot.replace("LTM ", "12 meses até o ")) + (blk.base && blk.base !== rot ? " (contábil: " + esc(blk.base.replace("LTM ", "12 meses até o ")) + ")" : "") + "</dd></div><div><dt>Fórmula</dt><dd>" + esc(d.f) + "</dd></div></dl>";
    var ins = r[2] || {}, ks = Object.keys(ins);
    if (ks.length) h += '<div class="tabela-rolagem"><table class="tabela trilha-tab"><thead><tr><th>Insumo</th><th class="n">Valor</th></tr></thead><tbody>' + ks.map(function (k) {
      var v = ins[k]; return "<tr><td>" + esc(k) + '</td><td class="n">' + (typeof v === "number" ? num(v, Math.abs(v) < 10 ? 4 : 0) : esc(v == null ? "—" : v)) + "</td></tr>";
    }).join("") + "</tbody></table></div>";
    if (r[3]) h += '<p class="nota"><strong>Observação:</strong> ' + esc(r[3]) + "</p>";
    if (d.o) h += '<p class="nota"><strong>Metodologia:</strong> ' + esc(d.o) + "</p>";
    return h + '<p class="nota">Insumos em dinheiro estão em R$ mil. Para ver as contas da CVM, clique na linha correspondente das demonstrações.</p>';
  }
  function painelOrigem() {
    var painel = document.getElementById("trilha"), corpo = document.getElementById("trilha-corpo"), quem = null;
    if (!painel) return null;
    function fechar() { painel.hidden = true; if (quem) quem.focus(); }
    painel.querySelector("[data-fechar-trilha]").addEventListener("click", fechar);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !painel.hidden) fechar(); });
    return function (html, botao) { quem = botao; corpo.innerHTML = html; corpo.scrollTop = 0; painel.hidden = false; painel.querySelector("[data-fechar-trilha]").focus(); };
  }
  return { CORES: CORES, num: num, fmt: fmt, esc: esc, norm: norm, json: json, csv: baixarCsv, grafico: grafico, periodo: periodo,
    origemLinha: origemLinha, origemInd: origemInd, painelOrigem: painelOrigem };
})();

/* ---------- abas acessíveis, ordenação, glossário aberto pelo endereço */
(function () {
  "use strict";
  document.querySelectorAll("[data-abas]").forEach(function (g) {
    var bs = Array.prototype.slice.call(g.querySelectorAll("[role=tab]")), par = g.getAttribute("data-param");
    function ir(b, foco) {
      bs.forEach(function (o) {
        var on = o === b; o.setAttribute("aria-selected", on ? "true" : "false"); o.tabIndex = on ? 0 : -1;
        document.getElementById(o.getAttribute("aria-controls")).hidden = !on;
      });
      if (foco) b.focus();
    }
    bs.forEach(function (b, i) {
      b.addEventListener("click", function () { ir(b); });
      b.addEventListener("keydown", function (e) {
        var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (d) { e.preventDefault(); ir(bs[(i + d + bs.length) % bs.length], true); }
      });
    });
    var pedido = par && new URLSearchParams(location.search).get(par);
    ir(bs.filter(function (b) { return pedido && b.getAttribute("data-valor") === pedido; })[0] || bs[0]);
  });

  var ord = document.querySelector("[data-ordenar]");
  if (ord) ord.addEventListener("change", function () {
    var corpo = document.querySelector(ord.getAttribute("data-ordenar")), k = "data-" + ord.value, desc = ord.selectedOptions[0].hasAttribute("data-desc");
    Array.prototype.slice.call(corpo.children).sort(function (a, b) {
      var r = a.getAttribute(k).localeCompare(b.getAttribute(k), "pt-BR") || a.getAttribute("data-nome").localeCompare(b.getAttribute("data-nome"), "pt-BR");
      return desc && a.getAttribute(k) !== b.getAttribute(k) ? -r : r;
    }).forEach(function (l) { corpo.appendChild(l); });
  });

  function abrirAlvo() {
    var id = decodeURIComponent(location.hash.slice(1)), a = id && document.getElementById(id);
    if (!a) return;
    for (var d = a; d; d = d.parentElement) if (d.tagName === "DETAILS") d.open = true;
    if (id === "contas") a.querySelector("details").open = true;
    a.scrollIntoView();
  }
  window.addEventListener("hashchange", abrirAlvo);
  if (document.getElementById("glossario")) abrirAlvo();
})();

/* ---------- gráficos da página da empresa */
(function () {
  "use strict";
  var raiz = document.querySelector("[data-graficos]"), D = PQ.json("dados-graf");
  if (!raiz || !D) return;
  var C = PQ.CORES, emp = document.querySelector("h1").textContent;
  var DEF = {
    receita: { b: "l", s: [["receita_liquida", "Receita líquida"]] }, ebitda: { b: "l", s: [["ebitda", "EBITDA"]] }, lucro: { b: "l", s: [["lucro_liquido", "Lucro líquido"]] },
    divida: { b: "l", s: [["divida_bruta", "Dívida bruta"], ["divida_liquida", "Dívida líquida"]] },
    margens: { b: "i", s: [["margem_bruta", "Bruta"], ["margem_ebitda", "EBITDA"], ["margem_ebit", "EBIT"], ["margem_liquida", "Líquida"]] },
    rentab: { b: "i", s: [["roe", "ROE"], ["roic", "ROIC"], ["roa", "ROA"]] }
  };
  var ROT = { anual: "anual", acumulado: "acumulado do ano", trimestre: "trimestre isolado", ltm: "12 meses" };
  function tudo(tipo) {
    var d = D[tipo];
    raiz.querySelectorAll("[data-graf]").forEach(function (el) {
      var g = DEF[el.getAttribute("data-graf")], linha = g.b === "i", t = tipo, dd = d;
      if (el.getAttribute("data-graf") === "rentab" && (tipo === "trimestre" || tipo === "acumulado")) { t = "ltm"; dd = D.ltm; }
      el.closest("figure").querySelector("[data-graf-per]").textContent = el.getAttribute("data-graf") === "divida" ? "" : ", " + ROT[t];
      PQ.grafico(el, {
        cats: dd.rot, tipo: linha ? "linha" : "barra", h: 240,
        series: g.s.map(function (s, i) { return { n: s[1], v: dd[g.b][s[0]] || dd.rot.map(function () { return null; }), c: C[i] }; }).filter(function (s) { return s.v.some(function (v) { return v !== null; }); }),
        eixo: function (v) { return linha ? PQ.num(v, 0) + "%" : PQ.num(v, 0); }, valor: function (v) { return linha ? PQ.num(v, 1) + "%" : "R$ " + PQ.num(v, 0) + " mi"; },
        alt: el.closest("figure").querySelector("strong").textContent + " de " + emp + ", " + ROT[t]
      });
    });
  }
  var bs = document.querySelectorAll("[data-graf-tipo] button");
  bs.forEach(function (b) { b.addEventListener("click", function () { bs.forEach(function (o) { o.setAttribute("aria-pressed", o === b ? "true" : "false"); }); tudo(b.getAttribute("data-t")); }); });
  tudo("trimestre");
})();

/* ---------- comparativo da carteira */
(function () {
  "use strict";
  var D = PQ.json("dados-cmp"), f = document.querySelector("[data-cmp]");
  if (!D || !f) return;
  var $ = function (s) { return document.querySelector("[data-cmp-" + s + "]"); }, el = f.elements, esc = PQ.esc;
  var NAT = { contabil: "dado contábil", calculado: "indicador calculado", mercado: "indicador de mercado" };
  var dimDe = function (id) { return D.dimensoes.filter(function (d) { return d.id === id; })[0]; };
  function ehLinha(i) { return D.defs[i].un === "R$ mil" && D.empresas[D.ordem[0]].s.ltm.l[i] !== undefined && dimDe("contabil").itens.indexOf(i) >= 0; }
  function val(tk, tipo, i, idx) {
    var s = D.empresas[tk].s[tipo];
    if (ehLinha(i)) { var v = s.l[i][idx]; return v === null || v === undefined ? null : [v, 0]; }
    return (s.i[i] || [])[idx] || null;
  }
  function txt(x, un) { return x ? PQ.fmt(x[0], un) + (x[1] ? " ‡" : "") : "—"; }
  function rotP(p, t, nat) { return p.indexOf("Atual") === 0 ? "12 meses até o " + D.referencia + (nat === "mercado" ? ", com a cotação de " + p.slice(7, -1) : nat ? "" : "; indicadores de mercado com a cotação de " + p.slice(7, -1)) : t === "ltm" ? "12 meses até o " + p : t === "anual" ? "exercício de " + p : p + ", trimestre isolado"; }

  f.hidden = false; $("saida").hidden = false; $("estatica").hidden = true;
  var q = new URLSearchParams(location.search);
  if (q.get("e")) { var pe = q.get("e").split(","); if (pe.some(function (t) { return D.ordem.indexOf(t) >= 0; })) Array.prototype.forEach.call(el.e, function (c) { c.checked = pe.indexOf(c.value) >= 0; }); }
  if (D.empresas[D.ordem[0]].s[q.get("t")]) el.t.value = q.get("t");
  var ini = D.defs[q.get("i")] ? q.get("i") : null;
  if (ini) el.d.value = D.dimensoes.filter(function (d) { return d.itens.indexOf(ini) >= 0; })[0].id;
  function opInd(sel) { el.i.innerHTML = dimDe(el.d.value).itens.map(function (i) { return '<option value="' + i + '">' + esc(D.defs[i].n) + "</option>"; }).join(""); if (sel) el.i.value = sel; }
  function opPer(sel) {
    var r = D.empresas[D.ordem[0]].s[el.t.value].rot;
    el.p.innerHTML = r.map(function (x, i) { return '<option value="' + i + '">' + esc(x) + "</option>"; }).reverse().join("");
    if (sel && r.indexOf(sel) >= 0) el.p.value = r.indexOf(sel);
  }
  opInd(ini); opPer(q.get("p"));

  /* maior e menor: só entre empresas do mesmo setor, ou entre todas quando a regra do indicador permite */
  function destaques(tks, i, tipo, idx) {
    var regra = D.regras[D.defs[i].c], grupos = {}, out = {};
    if (D.defs[i].c === "tamanho") return out;
    tks.forEach(function (t) { var x = val(t, tipo, i, idx); if (x && !x[1]) { var k = regra.destaque ? "*" : D.empresas[t].subsetor; (grupos[k] = grupos[k] || []).push([t, x[0]]); } });
    Object.keys(grupos).forEach(function (k) {
      var g = grupos[k].sort(function (a, b) { return b[1] - a[1]; });
      if (g.length > 1 && g[0][1] !== g[g.length - 1][1]) { var c = k === "*" ? "" : " do setor"; out[g[0][0]] = "maior" + c; out[g[g.length - 1][0]] = "menor" + c; }
    });
    return out;
  }
  var tabela = [];
  function tudo() {
    var tks = Array.prototype.filter.call(el.e, function (c) { return c.checked; }).map(function (c) { return c.value; });
    var erro = $("erro"), saida = $("saida");
    if (!tks.length) { erro.hidden = false; erro.textContent = "Escolha pelo menos uma empresa."; saida.hidden = true; return; }
    erro.hidden = true; saida.hidden = false;
    var i = el.i.value, t = el.t.value, idx = +el.p.value, d = D.defs[i], per = D.empresas[D.ordem[0]].s[t].rot[idx], regra = D.regras[d.c];
    history.replaceState(null, "", "?" + new URLSearchParams({ e: tks.join(","), i: i, t: t, p: per }) + location.hash);
    $("titulo").textContent = d.n;
    $("desc").innerHTML = esc(rotP(per, t, d.nat).replace(/^./, function (c) { return c.toUpperCase(); })) + ". " + (d.t ? esc(d.t) + " " : "") + '<span class="etq">' + NAT[d.nat] + "</span>";
    $("regra").innerHTML = "<strong>" + esc(regra.titulo) + ".</strong> " + esc(regra.texto);
    /* barras: por setor quando a comparação ampla não vale */
    var setores = []; tks.forEach(function (k) { var s = regra.destaque ? "" : D.empresas[k].subsetor; if (setores.indexOf(s) < 0) setores.push(s); });
    var vs = tks.map(function (k) { return val(k, t, i, idx); }), validos = vs.filter(Boolean).map(function (x) { return x[0]; });
    var max = Math.max.apply(null, [0].concat(validos)), min = Math.min.apply(null, [0].concat(validos)), amp = max - min || 1, dst = destaques(tks, i, t, idx);
    $("barras").innerHTML = !validos.length ? '<p class="semdado">' + esc(d.n) + " não é calculado neste tipo de período. Escolha 12 meses ou exercício.</p>" : setores.map(function (s) {
      return '<div class="cmp-grupo">' + (s ? "<h3>" + esc(s) + "</h3>" : "") + tks.filter(function (k) { return !s || D.empresas[k].subsetor === s; }).map(function (k) {
        var x = val(k, t, i, idx), n = D.ordem.indexOf(k), w = x ? Math.abs(x[0]) / amp * 100 : 0, l = x ? ((x[0] < 0 ? x[0] : 0) - min) / amp * 100 : 0;
        return '<div class="cmp-l"><span class="cmp-n">' + esc(D.empresas[k].nome) + " <small>" + k + '</small></span><span class="cmp-b" aria-hidden="true"><i style="left:' + l + "%;width:" + w + "%;background:" + PQ.CORES[n] + '"></i></span><span class="cmp-v"><strong>' + (x ? txt(x, d.un) : "sem valor") + "</strong>" + (dst[k] ? " <small>" + dst[k] + "</small>" : "") + "</span></div>";
      }).join("") + "</div>";
    }).join("");
    /* histórico */
    var rot = D.empresas[D.ordem[0]].s[t].rot, mercado = d.nat === "mercado";
    var idxs = rot.map(function (_, k) { return k; }).filter(function (k) { return mercado || rot[k].indexOf("Atual") !== 0; });
    $("hist-desc").textContent = { ltm: "12 meses encerrados em cada trimestre", anual: "Por exercício", trimestre: "Por trimestre isolado" }[t] + (mercado && t === "ltm" ? "; “Atual” usa a cotação mais recente." : ".");
    PQ.grafico($("hist"), {
      cats: idxs.map(function (k) { return rot[k]; }), tipo: "linha", h: 320, alt: "Histórico de " + d.n + " das empresas selecionadas",
      series: tks.map(function (k) { return { n: D.empresas[k].nome, c: PQ.CORES[D.ordem.indexOf(k)], v: idxs.map(function (z) { var x = val(k, t, i, z); return x ? x[0] : null; }) }; }),
      eixo: function (v) { return d.un === "%" ? PQ.num(v * 100, 0) + "%" : d.un === "x" ? PQ.num(v, 1) + "x" : d.un === "R$ mil" ? PQ.num(v / 1e6, Math.abs(v) < 1e6 && v ? 1 : 0) + " bi" : PQ.num(v, 0); },
      valor: function (v) { return PQ.fmt(v, d.un); }
    });
    /* tabela da dimensão */
    var dim = dimDe(el.d.value);
    $("tab-t").textContent = dim.nome + ": todos os indicadores"; $("tab-desc").textContent = rotP(per, t).replace(/^./, function (c) { return c.toUpperCase(); }) + ". Clique em um indicador para ver o gráfico.";
    tabela = [[dim.nome + ", " + per].concat(tks)];
    $("tabela").innerHTML = '<div class="tabela-rolagem" tabindex="0" role="region" aria-label="Tabela comparativa"><table class="tabela tabela-num fixa"><thead><tr><th scope="col">Indicador</th>' + tks.map(function (k) { return '<th scope="col" class="n">' + k + "</th>"; }).join("") + "</tr></thead><tbody>" +
      dim.itens.map(function (m) {
        var ds = destaques(tks, m, t, idx), cel = tks.map(function (k) { return txt(val(k, t, m, idx), D.defs[m].un); });
        tabela.push([D.defs[m].n].concat(cel));
        return "<tr" + (m === i ? ' class="ativo"' : "") + '><th scope="row"><button type="button" class="linha-bt" data-i="' + m + '">' + esc(D.defs[m].n) + "</button><small>" + NAT[D.defs[m].nat] + "</small></th>" + cel.map(function (c, k) { var z = ds[tks[k]]; return '<td class="n">' + c + (z ? "<small>" + z + "</small>" : "") + "</td>"; }).join("") + "</tr>";
      }).join("") + "</tbody></table></div>";
  }
  f.addEventListener("submit", function (e) { e.preventDefault(); });
  f.addEventListener("change", function (e) {
    if (e.target.name === "d") opInd();
    if (e.target.name === "t") { var at = el.p.selectedOptions[0].text; opPer(at); }
    tudo();
  });
  $("tabela").addEventListener("click", function (e) { var b = e.target.closest("[data-i]"); if (b) { el.i.value = b.getAttribute("data-i"); tudo(); document.getElementById("cmp-t").scrollIntoView({ block: "start" }); } });
  $("csv").addEventListener("click", function () { PQ.csv("comparativo_" + el.d.value + ".csv", tabela); });
  tudo();
})();

/* ---------- explorador da base */
(function () {
  "use strict";
  var raiz = document.getElementById("explorador"), D = PQ.json("dados-exp");
  if (!raiz || !D) return;
  var f = raiz.querySelector("[data-exp]"), el = f.elements, esc = PQ.esc, $ = function (s) { return raiz.querySelector("[data-exp-" + s + "]"); };
  var cache = {}, dados = null, linhaSel = null, abrir = PQ.painelOrigem(), tabela = [];
  f.hidden = false;
  function op(v, t) { return '<option value="' + v + '">' + esc(t) + "</option>"; }
  var pri = D.empresas.filter(function (e) { return e[2]; }), out = D.empresas.filter(function (e) { return !e[2]; });
  function porNome(a, b) { return a[1].localeCompare(b[1], "pt-BR"); }
  el.e.innerHTML = '<optgroup label="Carteira prioritária">' + pri.map(function (e) { return op(e[0], e[1] + " (" + e[0] + ")"); }).join("") + '</optgroup><optgroup label="Demais empresas">' + out.sort(porNome).map(function (e) { return op(e[0], e[1] + " (" + e[0] + ")"); }).join("") + "</optgroup>";
  el.g.innerHTML = '<optgroup label="Demonstrações">' + D.demonstracoes.map(function (g) { return op(g.id, g.nome); }).join("") + '</optgroup><optgroup label="Indicadores">' + D.categorias.map(function (g) { return op(g.id, g.nome); }).join("") + "</optgroup>";
  var q = new URLSearchParams(location.search), grupos = D.demonstracoes.concat(D.categorias);
  ["e", "g", "t"].forEach(function (k) { if (q.get(k)) { var antes = el[k].value; el[k].value = q.get(k); if (!el[k].value) el[k].value = antes; } });

  function carregar() {
    var tk = el.e.value;
    if (cache[tk]) { dados = cache[tk]; mostrar(); return; }
    $("corpo").hidden = true;
    $("estado").innerHTML = '<p class="carregando">Carregando os dados de ' + esc(tk) + "…</p>";
    fetch(raiz.getAttribute("data-base") + tk + ".json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) {
      cache[tk] = j; if (el.e.value === tk) { dados = j; mostrar(); }
    }).catch(function () {
      if (el.e.value !== tk) return;
      $("estado").innerHTML = '<div class="erro">Não foi possível carregar os dados de ' + esc(tk) + '. Verifique a conexão. <button type="button" class="bt">Tentar de novo</button></div>';
      $("estado").querySelector("button").addEventListener("click", carregar);
    });
  }
  function chaves(tipo) {
    var fim = dados.trimestres_fim;
    if (tipo === "anual") return dados.anos.map(function (a) { return { r: String(a), ano: String(a), f: "anual:" + a, s: "saldo:" + a + "-12-31", i: String(a) }; });
    return (tipo === "ltm" ? dados.ltm : dados.trimestres).map(function (t) { return { r: t, ano: "20" + t.slice(2), f: tipo + ":" + t, s: "saldo:" + fim[t], i: tipo === "ltm" ? "LTM " + t : t }; });
  }
  function valor(id, c, ind) {
    if (ind) { var b = dados.indicadores[c.i], r = b && b.v[id]; return r && r[0] !== null ? { v: r[0], al: r[1], k: c.i + "|" + id } : null; }
    var ch = (dados.periodos[c.f] || {})[id] ? c.f : c.s, x = (dados.periodos[ch] || {})[id];
    return x && x.v !== null ? { v: x.v, k: ch + "|" + id, misto: x.o.some(function (o) { return o[2] === "ind"; }) } : null;
  }
  function mostrar() {
    var tipo = el.t.value, g = grupos.filter(function (x) { return x.id === el.g.value; })[0], ind = g.id.indexOf("i-") === 0, cs = chaves(tipo);
    var anos = cs.map(function (c) { return c.ano; }).filter(function (a, i, l) { return l.indexOf(a) === i; }), ano = el.a.value;
    el.a.innerHTML = op("", "Todos") + anos.map(function (a) { return op(a, a); }).join(""); el.a.value = anos.indexOf(ano) >= 0 ? ano : ""; ano = el.a.value;
    var cols = cs.filter(function (c) { return !ano || c.ano === ano; });
    if (ind && tipo === "ltm") { var at = Object.keys(dados.indicadores).filter(function (k) { return k.indexOf("Atual") === 0; })[0]; if (at && (!ano || ano === at.slice(-5, -1))) cols = cols.concat({ r: at, ano: "", f: "", s: "", i: at }); }
    var termo = PQ.norm(el.q.value), linhas = g.linhas.filter(function (l) { return !termo || PQ.norm(l[1]).indexOf(termo) >= 0; });
    var nome = D.empresas.filter(function (e) { return e[0] === el.e.value; })[0][1];
    var url = new URLSearchParams(location.search); url.set("e", el.e.value); url.set("g", g.id); url.set("t", tipo);
    history.replaceState(null, "", "?" + url + location.hash);
    $("desc").innerHTML = "<strong>" + esc(nome) + ", " + esc(g.nome) + ".</strong> " + (ind ? "Calculado pela base com dados da CVM" + (g.id === "i-valuation" || g.id === "i-dividendos" || g.id === "i-mercado" ? " e cotação de fonte complementar" : "") + "." : "R$ milhões, demonstrações consolidadas da CVM; ⚠ marca valor da demonstração individual.") + ' <a href="' + raiz.getAttribute("data-emp") + el.e.value + '/">Página completa, com Excel e documentos</a>';
    var com = linhas.filter(function (l) { return cols.some(function (c) { return valor(l[0], c, ind); }); });
    $("corpo").hidden = !com.length;
    $("estado").innerHTML = com.length ? "" : '<p class="semdado">' + (termo && !linhas.length ? "Nenhuma linha com “" + esc(el.q.value) + "” neste grupo." : "Sem dados para essa combinação. Alguns indicadores só existem em 12 meses ou no ano.") + "</p>";
    if (!com.length) return;
    tabela = [[nome + ", " + g.nome].concat(cols.map(function (c) { return c.r; }))];
    if (!com.some(function (l) { return l[0] === linhaSel; })) linhaSel = com[0][0];
    $("tabela").innerHTML = '<div class="tabela-rolagem" tabindex="0" role="region" aria-label="' + esc(g.nome) + '"><table class="tabela tabela-num fixa"><thead><tr><th scope="col">' + (ind ? "Indicador" : "R$ milhões") + "</th>" + cols.map(function (c) { return '<th scope="col" class="n">' + esc(c.r) + "</th>"; }).join("") + "</tr></thead><tbody>" + com.map(function (l) {
      var un = ind ? D.defs[l[0]].un : null, reg = [l[1]];
      var h = "<tr" + (l[0] === linhaSel ? ' class="ativo"' : "") + '><th scope="row"><button type="button" class="linha-bt" data-l="' + l[0] + '" title="Ver histórico">' + esc(l[1]) + "</button></th>" + cols.map(function (c) {
        var x = valor(l[0], c, ind), t = x ? (ind ? PQ.fmt(x.v, un) + (x.al ? " ‡" : "") : PQ.num(x.v / 1000, 1) + (x.misto ? " ⚠" : "")) : "—"; reg.push(t);
        return '<td class="n">' + (x ? '<button type="button" class="valor-trilha" data-k="' + esc(x.k) + '" data-n="' + esc(l[1]) + '">' + t + "</button>" : '<span class="falta" title="Não disponível">—</span>') + "</td>";
      }).join("") + "</tr>"; tabela.push(reg); return h;
    }).join("") + "</tbody></table></div>";
    historico(g, ind, cs, tipo);
  }
  function historico(g, ind, cs, tipo) {
    var l = g.linhas.filter(function (x) { return x[0] === linhaSel; })[0], un = ind ? D.defs[l[0]].un : "R$ mil";
    $("hist-t").textContent = l[1];
    $("hist-d").textContent = (ind ? D.defs[l[0]].t + " Fórmula: " + D.defs[l[0]].f + ". " : "") + "Histórico completo, " + { anual: "por exercício", trimestre: "por trimestre isolado", ltm: "em 12 meses" }[tipo] + ". Clique no nome de outra linha para trocar.";
    PQ.grafico($("graf"), {
      cats: cs.map(function (c) { return c.r; }), tipo: un === "R$ mil" ? "barra" : "linha", h: 280, alt: l[1] + " de " + el.e.value,
      series: [{ n: l[1], c: PQ.CORES[0], v: cs.map(function (c) { var x = valor(l[0], c, ind); return x ? x.v : null; }) }],
      eixo: function (v) { return un === "%" ? PQ.num(v * 100, 0) + "%" : un === "x" ? PQ.num(v, 1) + "x" : un === "R$ mil" ? PQ.num(v / 1000, 0) : PQ.num(v, Math.abs(v) < 10 ? 1 : 0); }, valor: function (v) { return PQ.fmt(v, un); }
    });
  }
  raiz.addEventListener("click", function (e) {
    var l = e.target.closest("[data-l]"), v = e.target.closest(".valor-trilha");
    if (l) { linhaSel = l.getAttribute("data-l"); mostrar(); raiz.querySelector('[data-l="' + linhaSel + '"]').focus(); }
    if (v) { var k = v.getAttribute("data-k").split("|"); abrir(k[0].indexOf(":") > 0 ? PQ.origemLinha(dados, k[0], k[1], v.getAttribute("data-n")) : PQ.origemInd(dados, k[0], k[1], D.defs[k[1]]), v); }
  });
  f.addEventListener("submit", function (e) { e.preventDefault(); });
  f.addEventListener("input", function (e) { if (e.target.name === "q" && dados) mostrar(); });
  f.addEventListener("change", function (e) { if (e.target.name === "e") carregar(); else if (e.target.name !== "q" && dados) mostrar(); });
  $("csv").addEventListener("click", function () { PQ.csv(el.e.value + "_" + el.g.value + "_" + el.t.value + ".csv", tabela); });
  carregar();
})();
