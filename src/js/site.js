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
