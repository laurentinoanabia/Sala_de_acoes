/* Portfólio Sala de Ações — menu, busca global, filtros e abas de período. Sem dependências. */
(function () {
  "use strict";
  var rel = document.body.getAttribute("data-rel") || "";
  var norm = function (s) { return (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); };

  /* menu no celular */
  var bm = document.querySelector(".btn-menu"), menu = document.getElementById("menu");
  if (bm && menu) bm.addEventListener("click", function () {
    var ab = menu.classList.toggle("aberto");
    bm.setAttribute("aria-expanded", ab ? "true" : "false");
  });

  /* busca global */
  var caixa = document.getElementById("busca"), campo = document.getElementById("busca-campo"),
      lista = document.getElementById("busca-res"), indice = null, sel = -1, ultimoFoco = null;
  function carregar() {
    if (indice) return Promise.resolve(indice);
    return fetch(rel + "busca.json").then(function (r) { return r.json(); }).then(function (j) { indice = j; return j; })
      .catch(function () { indice = []; return indice; });
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function destacar(txt, termos) {
    var h = esc(txt);
    termos.forEach(function (t) {
      if (t.length < 2) return;
      var re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      h = h.replace(re, "<mark>$1</mark>");
    });
    return h;
  }
  function buscar() {
    var q = norm(campo.value.trim()); sel = -1;
    if (!q) { lista.innerHTML = '<li class="vazio">Digite para buscar empresas, análises, atividades e documentos.</li>'; return; }
    var termos = q.split(/\s+/);
    var res = indice.map(function (it) {
      var n = it.n, t = norm(it.t), p = 0;
      for (var i = 0; i < termos.length; i++) {
        if (n.indexOf(termos[i]) < 0) return null;
        p += (t.indexOf(termos[i]) >= 0 ? 10 : 1);
      }
      if (it.k === "Seção" || it.k === "Empresa" || it.k === "Estudo setorial") p += 3;
      return { it: it, p: p };
    }).filter(Boolean).sort(function (a, b) { return b.p - a.p; }).slice(0, 30);
    if (!res.length) { lista.innerHTML = '<li class="vazio">Nada encontrado para “' + esc(campo.value) + '”.</li>'; return; }
    lista.innerHTML = res.map(function (r) {
      var it = r.it;
      return '<li><a href="' + rel + it.u + '"><strong>' + esc(it.t) + '</strong><small>' + esc(it.a) + " · " + esc(it.k) +
        (it.y ? " · " + it.y : "") + "</small></a></li>";
    }).join("");
  }
  function abrir() {
    ultimoFoco = document.activeElement;
    caixa.hidden = false; document.body.style.overflow = "hidden";
    carregar().then(function () { buscar(); });
    campo.focus(); campo.select();
  }
  function fechar() { caixa.hidden = true; document.body.style.overflow = ""; if (ultimoFoco) ultimoFoco.focus(); }
  if (caixa) {
    document.querySelectorAll("[data-abrir-busca]").forEach(function (b) { b.addEventListener("click", abrir); });
    caixa.querySelector("[data-fechar-busca]").addEventListener("click", fechar);
    caixa.addEventListener("click", function (e) { if (e.target === caixa) fechar(); });
    campo.addEventListener("input", function () { if (indice) buscar(); });
    document.addEventListener("keydown", function (e) {
      var tag = (document.activeElement && document.activeElement.tagName) || "";
      if (e.key === "/" && caixa.hidden && !/INPUT|TEXTAREA|SELECT/.test(tag)) { e.preventDefault(); abrir(); return; }
      if (caixa.hidden) return;
      var links = lista.querySelectorAll("a");
      if (e.key === "Escape") { fechar(); }
      else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); if (!links.length) return;
        sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
        links.forEach(function (l, i) { l.setAttribute("aria-selected", i === sel ? "true" : "false"); });
        links[sel].scrollIntoView({ block: "nearest" });
      } else if (e.key === "Enter" && sel >= 0 && links[sel]) { e.preventDefault(); location.href = links[sel].href; }
      else if (e.key === "Tab") { /* mantém o foco dentro da caixa */
        var foc = [campo, caixa.querySelector("[data-fechar-busca]")].concat(Array.prototype.slice.call(links));
        var i = foc.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); foc[foc.length - 1].focus(); }
        else if (!e.shiftKey && i === foc.length - 1) { e.preventDefault(); foc[0].focus(); }
      }
    });
  }

  /* filtros dinâmicos: <div class="filtros" data-filtro-alvo="seletor"> com [data-filtro=chave] */
  document.querySelectorAll(".filtros[data-filtro-alvo]").forEach(function (f) {
    var itens = document.querySelectorAll(f.getAttribute("data-filtro-alvo"));
    var ctrls = f.querySelectorAll("[data-filtro]"), cont = f.querySelector(".filtro-cont"),
        vazio = f.getAttribute("data-vazio") ? document.querySelector(f.getAttribute("data-vazio")) : null;
    var params = new URLSearchParams(location.search);
    var mais = f.querySelector(".mais-filtros");
    if (mais && window.matchMedia("(max-width: 899px)").matches &&
        !["tipo", "ano", "projeto", "formato"].some(function (k) { return params.get(k); })) mais.open = false;
    ctrls.forEach(function (c) { var v = params.get(c.getAttribute("data-filtro")); if (v) c.value = v; });
    function aplicar() {
      var n = 0;
      itens.forEach(function (it) {
        var ok = true;
        ctrls.forEach(function (c) {
          var k = c.getAttribute("data-filtro"), v = c.value.trim();
          if (!v) return;
          if (k === "texto") { if (norm(it.getAttribute("data-texto") || it.textContent).indexOf(norm(v)) < 0) ok = false; }
          else if ((it.getAttribute("data-" + k) || "").split("|").indexOf(v) < 0) ok = false; /* "a|b" = mais de um valor */
        });
        it.hidden = !ok; if (ok) n++;
      });
      if (vazio) vazio.hidden = n > 0;
      if (cont) cont.textContent = n + (n === 1 ? " item" : " itens");
      var ativo = Array.prototype.some.call(ctrls, function (c) { return c.value.trim(); });
      /* esconde grupos (área, projeto) que ficaram vazios */
      var alvo = f.getAttribute("data-filtro-alvo"), raiz = document.querySelector(alvo.split(" ")[0]);
      if (raiz) raiz.querySelectorAll("[data-grupo]").forEach(function (g) {
        var algum = Array.prototype.some.call(g.querySelectorAll(alvo.split(" ").slice(1).join(" ") || "*"), function (el) { return !el.hidden; });
        g.hidden = !algum;
        if (g.tagName === "DETAILS") g.open = ativo || g.getAttribute("data-aberto") === "1";
      });
      var p = new URLSearchParams(location.search); /* mantém parâmetros de outros controles da página */
      ctrls.forEach(function (c) { var k = c.getAttribute("data-filtro"); if (c.value.trim()) p.set(k, c.value.trim()); else p.delete(k); });
      history.replaceState(null, "", (p.toString() ? "?" + p.toString() : location.pathname) + location.hash);
    }
    ctrls.forEach(function (c) { c.addEventListener(c.tagName === "INPUT" ? "input" : "change", aplicar); });
    aplicar();
  });

  /* abas de período (páginas das empresas) */
  var abas = document.querySelectorAll("[data-aba]");
  abas.forEach(function (b) {
    b.addEventListener("click", function () {
      abas.forEach(function (o) {
        var on = o === b;
        o.setAttribute("aria-selected", on ? "true" : "false");
        var p = document.getElementById(o.getAttribute("data-aba"));
        if (p) p.hidden = !on;
      });
    });
  });
})();
