(function () {
  "use strict";

  var SVG = "http://www.w3.org/2000/svg";
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function el(name, attrs, parent) {
    var node = document.createElementNS(SVG, name);
    Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (parent) parent.appendChild(node);
    return node;
  }

  /* ---------- Hero pipeline: animated pipes and data packets ---------- */
  var flow = document.querySelector(".flow");
  if (flow) {
    var pipes = flow.querySelectorAll(".pipes path");
    var packetLayer = flow.querySelector("#packets");
    var colours = ["#3e6ef3", "#ffb020", "#0d162f"];

    // A thin moving dashed line on top of each pipe
    pipes.forEach(function (p) {
      el("path", { d: p.getAttribute("d"), "class": "flowline" }, p.parentNode);
    });

    if (!reduceMotion) {
      // Each pipe carries several packets, staggered so the flow looks continuous.
      // Packets reaching the ingest step start the next segment slightly later,
      // so data visibly travels from left to right through the whole system.
      var stageDelay = { "p-s1": 0, "p-s2": 0.3, "p-s3": 0.6, "p-s4": 0.9, "p-ing": 1.6, "p-wh": 2.2, "p-o1": 2.8, "p-o2": 3.0, "p-o3": 3.2 };
      pipes.forEach(function (p, i) {
        var id = p.id;
        var len = p.getTotalLength();
        var dur = Math.max(1.4, len / 110);
        var count = id.indexOf("p-s") === 0 || id.indexOf("p-o") === 0 ? 2 : 3;
        for (var k = 0; k < count; k++) {
          var colour = colours[(i + k) % colours.length];
          var c = el("circle", { r: id === "p-ing" || id === "p-wh" ? 6 : 5, fill: colour, "class": "packet", opacity: 0 }, packetLayer);
          var begin = (stageDelay[id] || 0) + (k * dur) / count;
          el("animateMotion", { dur: dur + "s", begin: begin + "s", repeatCount: "indefinite", path: p.getAttribute("d") }, c);
          el("animate", { attributeName: "opacity", values: "0;1;1;0", keyTimes: "0;0.1;0.85;1", dur: dur + "s", begin: begin + "s", repeatCount: "indefinite" }, c);
        }
      });
    }
  }

  /* ---------- Architecture diagrams on project cards ----------
     data-flow="Stage::Tool::detail|Stage::Tool::detail|..."  data-orch="optional scheduler line"
     Drawn at the card's real width so text stays a fixed, readable size. */
  function fitText(t, maxW, minSize) {
    var size = parseFloat(getComputedStyle(t).fontSize);
    while (t.getComputedTextLength() > maxW && size > minSize) {
      size -= 0.5;
      t.style.fontSize = size + "px";
    }
  }

  function drawArchitecture(box) {
    box.innerHTML = "";
    var steps = box.getAttribute("data-flow").split("|").map(function (x) {
      var p = x.split("::");
      return { stage: p[0], label: p[1], sub: p[2] || "" };
    });
    var orch = box.getAttribute("data-orch");
    var n = steps.length;
    var cs = getComputedStyle(box);
    var W = Math.min(880, box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight));
    if (W < 200) return;
    var pad = 2, gap = Math.max(14, Math.min(30, W * 0.04));
    var bw = (W - pad * 2 - gap * (n - 1)) / n, bh = 60;
    var top = orch ? 48 : 8, H = top + bh + 30;
    var svg = el("svg", { width: W, height: H, viewBox: "0 0 " + W + " " + H, role: "img",
      "aria-label": "Architecture: " + steps.map(function (s) { return s.label; }).join(" to ") + (orch ? ". " + orch : "") }, box);
    var pipesLayer = el("g", {}, svg), nodesLayer = el("g", {}, svg), packetLayer = el("g", {}, svg);
    var cy = top + bh / 2;

    if (orch) {
      var ot = el("text", { x: W / 2, y: 17, "class": "a-orch-text" }, nodesLayer);
      ot.textContent = orch;
      var ow = Math.min(W - 4, ot.getComputedTextLength() + 28);
      var orect = el("rect", { x: (W - ow) / 2, y: 4, width: ow, height: 26, rx: 7, "class": "a-orch" }, nodesLayer);
      nodesLayer.insertBefore(orect, ot);
    }

    steps.forEach(function (st, i) {
      var x = pad + i * (bw + gap);
      var kind = /store/i.test(st.stage) ? "store" : (i === 0 || i === n - 1) ? "edge" : "step";
      el("rect", { x: x, y: top, width: bw, height: bh, rx: 9, "class": "a-box a-box--" + kind }, nodesLayer);
      var t1 = el("text", { x: x + bw / 2, y: top + (st.sub ? 24 : bh / 2), "class": "a-label a-label--" + kind }, nodesLayer);
      t1.textContent = st.label;
      fitText(t1, bw - 10, 9);
      if (st.sub) {
        var t2 = el("text", { x: x + bw / 2, y: top + 42, "class": "a-sub a-sub--" + kind }, nodesLayer);
        t2.textContent = st.sub;
        fitText(t2, bw - 10, 8);
      }
      var t3 = el("text", { x: x + bw / 2, y: top + bh + 20, "class": "a-stage" }, nodesLayer);
      t3.textContent = st.stage.toUpperCase();
      fitText(t3, bw + gap - 4, 7);
      if (orch && kind === "step") {
        el("path", { d: "M" + (x + bw / 2) + " 30 L" + (x + bw / 2) + " " + top, "class": "a-orch-line" }, pipesLayer);
      }
      if (i < n - 1) {
        var d = "M" + (x + bw) + " " + cy + " L" + (x + bw + gap) + " " + cy;
        el("path", { d: d, "class": "a-pipe" }, pipesLayer);
        el("path", { d: d, "class": "a-flow" }, pipesLayer);
      }
    });

    if (!reduceMotion) {
      var full = "M" + pad + " " + cy + " L" + (W - pad) + " " + cy;
      ["#3e6ef3", "#ffb020"].forEach(function (colour, k) {
        // Hidden until its animation starts, so it never sits at the corner (0,0) while waiting
        var begin = (k * (1.1 + n * 0.25)) + "s";
        var c = el("circle", { r: 4.5, fill: colour, "class": "packet", visibility: "hidden" }, packetLayer);
        el("set", { attributeName: "visibility", to: "visible", begin: begin }, c);
        el("animateMotion", { dur: (2.2 + n * 0.5) + "s", begin: begin, repeatCount: "indefinite", path: full }, c);
      });
    }
  }

  var archBoxes = document.querySelectorAll(".mini[data-flow]");
  function drawAll() { archBoxes.forEach(drawArchitecture); }
  var lastWidth = window.innerWidth, resizeTimer;
  window.addEventListener("resize", function () {
    if (window.innerWidth === lastWidth) return;
    lastWidth = window.innerWidth;
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(drawAll, 150);
  });
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(drawAll); } else { drawAll(); }

  /* ---------- Status ticker ---------- */
  var ticker = document.getElementById("ticker");
  if (ticker && !reduceMotion) {
    var lines = [
      "dbt build: 61 of 61 checks passed",
      "incremental run = full rebuild: 0 differences in 43,910 orders",
      "source freshness: OK",
      "late events reprocessed: 806",
      "load is idempotent: safe to rerun any day",
      "Airflow DAG: load_raw >> freshness >> dbt_build"
    ];
    var i = 0;
    setInterval(function () {
      ticker.style.opacity = 0;
      setTimeout(function () {
        i = (i + 1) % lines.length;
        ticker.textContent = lines[i];
        ticker.style.opacity = 1;
      }, 350);
    }, 3200);
  }

  /* ---------- Reveal on scroll ---------- */
  var revealTargets = document.querySelectorAll("section h2, .section-lead, .timeline > li, .card, .skill, .rec__list li, .flow-scroll");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-visible"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    revealTargets.forEach(function (t) { t.classList.add("reveal"); io.observe(t); });
  }

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector(".nav__toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { links.classList.remove("is-open"); toggle.setAttribute("aria-expanded", "false"); }
    });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
