(function () {
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  function setOpen(open) {
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    var label = toggle.querySelector(".visually-hidden");
    if (label) {
      label.textContent = open ? toggle.getAttribute("data-close") : toggle.getAttribute("data-open");
    }
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      setOpen(!nav.classList.contains("is-open"));
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false);
        toggle.focus();
      }
    });
    document.addEventListener("click", function (event) {
      if (!nav.classList.contains("is-open")) return;
      if (nav.contains(event.target) || toggle.contains(event.target)) return;
      setOpen(false);
    });
  }

  var faded = document.querySelectorAll(".rv");
  for (var n = 0; n < faded.length; n++) {
    faded[n].style.opacity = "1";
    faded[n].classList.add("is-in");
  }

  var form = document.getElementById("contact-form");
  if (!form) return;
  var status = document.getElementById("form-status");

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var invalid = false;
    var fields = form.querySelectorAll("[required]");
    for (var i = 0; i < fields.length; i++) {
      var field = fields[i];
      var ok = field.value.trim() !== "";
      field.setAttribute("aria-invalid", ok ? "false" : "true");
      var error = document.getElementById(field.id + "-error");
      if (error) error.hidden = ok;
      if (!ok && !invalid) {
        invalid = true;
        field.focus();
      }
    }
    if (invalid) {
      status.hidden = true;
      return;
    }

    var email = form.getAttribute("data-email") || "";
    if (email) {
      var data = new FormData(form);
      var subject = String(data.get("request") || "BioSAND") + " — " + String(data.get("organization") || "");
      var body = [
        String(data.get("name") || ""),
        String(data.get("organization") || ""),
        String(data.get("request") || ""),
        "",
        String(data.get("message") || "")
      ].join("\n");
      window.location.href = "mailto:" + email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      status.hidden = false;
      status.textContent = form.getAttribute("data-mailto");
      return;
    }

    status.hidden = false;
    status.textContent = form.getAttribute("data-pending");
  });

})();

(function () {
  var motionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
  var progress = document.querySelector(".scroll-progress");
  var header = document.querySelector(".site-header");
  var heroImg = document.querySelector(".hero-frame img");
  var scrollTick = false;

  function paintScroll() {
    scrollTick = false;
    var y = window.scrollY || document.documentElement.scrollTop || 0;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var amount = max > 0 ? Math.min(1, Math.max(0, y / max)) : 0;
    if (progress) progress.style.setProperty("--scroll", amount.toFixed(4));
    if (header) header.classList.toggle("is-scrolled", y > 8);
    if (!heroImg) return;
    if (motionQuery.matches) {
      heroImg.style.translate = "0 0";
      return;
    }
    var rect = heroImg.getBoundingClientRect();
    var delta = rect.top + rect.height * 0.5 - window.innerHeight * 0.45;
    var limit = Math.max(4, rect.height * 0.04);
    var shift = Math.max(-limit, Math.min(limit, delta * -0.035));
    heroImg.style.translate = "0 " + shift.toFixed(2) + "px";
  }

  function requestScrollPaint() {
    if (scrollTick) return;
    scrollTick = true;
    window.requestAnimationFrame(paintScroll);
  }

  window.addEventListener("scroll", requestScrollPaint, { passive: true });
  window.addEventListener("resize", requestScrollPaint);
  requestScrollPaint();

  var glossy = document.querySelectorAll(".card, .principle, .offer");
  for (var g = 0; g < glossy.length; g++) {
    glossy[g].addEventListener("pointermove", function (event) {
      var rect = event.currentTarget.getBoundingClientRect();
      var x = event.clientX - rect.left;
      var yPos = event.clientY - rect.top;
      event.currentTarget.style.setProperty("--sx", x + "px");
      event.currentTarget.style.setProperty("--sy", yPos + "px");
    });
  }

  var chains = document.querySelectorAll("[data-chain]");
  for (var c = 0; c < chains.length; c++) {
    bindChain(chains[c]);
  }

  function bindChain(chain) {
    var nodes = chain.querySelectorAll(".chain-node");
    var panels = chain.querySelectorAll(".chain-panel");
    var flow = chain.querySelector(".chain-flow");

    function select(id, pulse) {
      if (chain.getAttribute("data-selected") === id) return;
      chain.setAttribute("data-selected", id);
      for (var i = 0; i < nodes.length; i++) {
        var on = nodes[i].getAttribute("aria-controls") === id;
        nodes[i].classList.toggle("is-on", on);
        nodes[i].setAttribute("aria-selected", on ? "true" : "false");
      }
      for (var p = 0; p < panels.length; p++) {
        var active = panels[p].id === id;
        panels[p].classList.toggle("is-on", active);
        if (active) panels[p].removeAttribute("hidden");
        else panels[p].setAttribute("hidden", "");
      }
      if (pulse && flow && !motionQuery.matches) {
        flow.classList.remove("is-pulsing");
        void flow.offsetWidth;
        flow.classList.add("is-pulsing");
      }
    }

    for (var n = 0; n < nodes.length; n++) {
      nodes[n].addEventListener("click", function (event) {
        select(event.currentTarget.getAttribute("aria-controls"), true);
      });
      nodes[n].addEventListener("pointerenter", function (event) {
        if (event.pointerType !== "mouse") return;
        select(event.currentTarget.getAttribute("aria-controls"), true);
      });
      nodes[n].addEventListener("keydown", function (event) {
        var list = Array.prototype.slice.call(nodes);
        var index = list.indexOf(event.currentTarget);
        var dir = document.documentElement.getAttribute("dir") === "rtl" ? -1 : 1;
        var next = index;
        if (event.key === "ArrowRight") next = index + dir;
        else if (event.key === "ArrowLeft") next = index - dir;
        else if (event.key === "ArrowDown") next = index + 1;
        else if (event.key === "ArrowUp") next = index - 1;
        else if (event.key === "Home") next = 0;
        else if (event.key === "End") next = list.length - 1;
        else return;
        event.preventDefault();
        if (next < 0) next = list.length - 1;
        if (next >= list.length) next = 0;
        select(list[next].getAttribute("aria-controls"), true);
        list[next].focus();
      });
    }

    if (nodes.length) select(nodes[0].getAttribute("aria-controls"), false);
  }
})();
