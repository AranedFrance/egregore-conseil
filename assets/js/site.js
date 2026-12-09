/* EGREGORE CONSEIL — animations et interactions */
(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.remove("no-js");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* En-tête + barre de progression */
  var header = document.querySelector(".site-header");
  var progress = document.querySelector(".progress");
  var timeline = document.querySelector(".timeline");
  var fill = timeline && timeline.querySelector(".fill");
  var ticking = false;

  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle("scrolled", y > 30);
    var max = doc.scrollHeight - window.innerHeight;
    if (progress) progress.style.transform = "scaleX(" + (max > 0 ? y / max : 0) + ")";
    if (fill) {
      var r = timeline.getBoundingClientRect();
      var p = (window.innerHeight * 0.6 - r.top) / r.height;
      p = Math.max(0, Math.min(1, p));
      fill.style.transform = "scaleY(" + p + ")";
      timeline.querySelectorAll(".step").forEach(function (s) {
        s.classList.toggle("on", s.getBoundingClientRect().top < window.innerHeight * 0.6);
      });
    }
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });
  onScroll();

  /* Menu mobile */
  var burger = document.querySelector(".burger");
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () { document.body.classList.remove("menu-open"); });
    });
  }

  /* Compteurs */
  function count(el) {
    var target = parseFloat(el.dataset.count);
    if (reduce) { el.firstChild.nodeValue = target; return; }
    var start = parseFloat(el.dataset.from || 0);
    var dur = 1800;
    var t0 = null;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur);
      var e = 1 - Math.pow(1 - k, 4);
      el.firstChild.nodeValue = Math.round(start + (target - start) * e);
      if (k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  if (!reduce) {
    document.querySelectorAll("[data-count]").forEach(function (el) {
      el.firstChild.nodeValue = el.dataset.from || 0;
    });
  }

  /* Apparitions au défilement */
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      var el = en.target;
      el.classList.add("in");
      if (el.dataset.count) count(el);
      io.unobserve(el);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
  document.querySelectorAll(".reveal, .reveal-stagger, [data-count], .feature-media, .cta .hull").forEach(function (el) {
    io.observe(el);
  });

  /* Halo qui suit la souris sur les cartes */
  document.querySelectorAll(".card").forEach(function (c) {
    c.addEventListener("pointermove", function (e) {
      var r = c.getBoundingClientRect();
      c.style.setProperty("--mx", e.clientX - r.left + "px");
      c.style.setProperty("--my", e.clientY - r.top + "px");
    });
  });

  /* Parallaxe légère du halo du hero */
  var glow = document.querySelector(".hero-glow");
  var lines = document.querySelector(".hero-lines");
  if (!reduce && (glow || lines) && window.matchMedia("(pointer: fine)").matches) {
    window.addEventListener("pointermove", function (e) {
      var x = e.clientX / window.innerWidth - 0.5;
      var y = e.clientY / window.innerHeight - 0.5;
      if (lines) lines.style.transform = "translate(" + x * -14 + "px," + y * -10 + "px)";
      if (glow) glow.style.translate = x * 40 + "px " + y * 30 + "px";
    }, { passive: true });
  }

  /* Formulaire de contact : ouvre la messagerie avec la demande pré-remplie */
  var form = document.querySelector("#contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = new FormData(form);
      var status = form.querySelector(".form-status");
      if (!f.get("prenom") || !f.get("nom") || !f.get("email")) {
        status.textContent = "Merci de renseigner votre prénom, votre nom et votre e-mail.";
        return;
      }
      var subject = "Demande de rendez-vous — " + f.get("prenom") + " " + f.get("nom");
      var body = [
        "Prénom : " + f.get("prenom"),
        "Nom : " + f.get("nom"),
        "E-mail : " + f.get("email"),
        "Téléphone : " + (f.get("telephone") || "—"),
        "Vous êtes : " + f.get("profil"),
        "Problématique principale : " + f.get("sujet"),
        "",
        f.get("message") || ""
      ].join("\n");
      window.location.href = "mailto:es@egregoreconseil.com?subject=" +
        encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      status.textContent = "Votre messagerie s'ouvre avec votre demande pré-remplie. Il ne reste qu'à l'envoyer.";
    });
  }

  var y = document.querySelector("[data-year]");
  if (y) y.textContent = new Date().getFullYear();
})();
