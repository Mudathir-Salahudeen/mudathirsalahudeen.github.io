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

  /* ---------- Mini pipelines on project cards ---------- */
  document.querySelectorAll(".mini[data-steps]").forEach(function (box) {
    var steps = box.getAttribute("data-steps").split("|");
    var lg = box.classList.contains("mini--lg");
    var w = lg ? 380 : 520, h = 110, pad = lg ? 40 : 48, y = 46;
    var svg = el("svg", { viewBox: "0 0 " + w + " " + h, role: "img", "aria-label": "Data flow: " + steps.join(" to ") }, box);
    var gap = (w - pad * 2) / (steps.length - 1);
    var d = "M" + pad + " " + y + " L" + (w - pad) + " " + y;
    el("path", { d: d, "class": "m-line" }, svg);
    el("path", { d: d, "class": "m-flow" }, svg);
    steps.forEach(function (s, i) {
      var x = pad + gap * i;
      el("circle", { cx: x, cy: y, r: 9, "class": "m-node" + (i === steps.length - 1 ? " last" : "") }, svg);
      var t = el("text", { x: x, y: y + 34, "class": "m-label" }, svg);
      t.textContent = s.replace(/&amp;/g, "&");
    });
    if (!reduceMotion) {
      for (var k = 0; k < 2; k++) {
        var c = el("circle", { r: 5, fill: k ? "#ffb020" : "#3e6ef3", "class": "packet" }, svg);
        el("animateMotion", { dur: "3.2s", begin: (k * 1.6) + "s", repeatCount: "indefinite", path: d }, c);
      }
    }
  });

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
