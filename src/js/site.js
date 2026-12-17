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

  reveal();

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

  function reveal() {
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return;
    document.documentElement.setAttribute("data-reveal", "on");
    var nodes = document.querySelectorAll([
      ".hero-copy",
      ".hero-figure",
      ".page-head .wrap > *",
      ".section .wrap > h2",
      ".section .wrap > .lede",
      ".section .wrap > p",
      ".stack > *",
      ".card",
      ".offer",
      ".principle",
      ".quote",
      ".stage",
      ".split > .shot",
      ".note",
      ".band .wrap > *",
      ".contact-grid > *",
      ".footer-grid > *",
      ".legal-section",
      ".related-list"
    ].join(","));
    var seen = [];
    for (var i = 0; i < nodes.length; i++) {
      if (seen.indexOf(nodes[i]) === -1) seen.push(nodes[i]);
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-in");
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.14, rootMargin: "0px 0px -8% 0px" });
    seen.forEach(function (node) {
      var parent = node.parentElement;
      var index = parent ? Array.prototype.indexOf.call(parent.children, node) : 0;
      node.classList.add("rv");
      node.style.setProperty("--d", String(index < 0 ? 0 : index));
      observer.observe(node);
    });
  }
})();
