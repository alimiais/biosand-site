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
    var closeButton = nav.querySelector("[data-nav-close]");
    if (closeButton) {
      closeButton.addEventListener("click", function () {
        setOpen(false);
        toggle.focus();
      });
    }
    var backdrop = document.querySelector("[data-nav-backdrop]");
    if (backdrop) {
      backdrop.addEventListener("click", function () {
        setOpen(false);
      });
    }
    nav.addEventListener("click", function (event) {
      if (event.target.closest && event.target.closest("a") && nav.classList.contains("is-open")) {
        setOpen(false);
      }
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

  mountMotes();

  var chains = document.querySelectorAll("[data-chain]");
  for (var c = 0; c < chains.length; c++) {
    bindChain(chains[c]);
  }

  function mountMotes() {
    if (motionQuery.matches) return;
    var canvases = document.querySelectorAll("canvas[data-motes]");
    for (var i = 0; i < canvases.length; i++) startMotes(canvases[i]);
  }

  function moteSprite(rgb) {
    var sprite = document.createElement("canvas");
    sprite.width = 32;
    sprite.height = 32;
    var g = sprite.getContext("2d");
    var grad = g.createRadialGradient(16, 16, 0, 16, 16, 16);
    grad.addColorStop(0, "rgba(" + rgb + ",0.95)");
    grad.addColorStop(0.42, "rgba(" + rgb + ",0.5)");
    grad.addColorStop(1, "rgba(" + rgb + ",0)");
    g.fillStyle = grad;
    g.beginPath();
    g.arc(16, 16, 16, 0, Math.PI * 2);
    g.fill();
    return sprite;
  }

  function startMotes(canvas) {
    var ctx = canvas.getContext("2d");
    var parent = canvas.parentElement;
    if (!ctx || !parent) return;
    var sprites = {
      gold: moteSprite("201,168,76"),
      ruh: moteSprite("168,156,255")
    };
    var dots = [];
    var running = false;
    var rafId = 0;
    var last = 0;
    var dpr = 1;
    var lastW = 0;
    var lastH = 0;

    function resize() {
      var rect = parent.getBoundingClientRect();
      var w = Math.max(1, Math.round(rect.width));
      var h = Math.max(1, Math.round(rect.height));
      if (w === lastW && h === lastH) return;
      lastW = w;
      lastH = h;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.floor(w * dpr);
      canvas.height = Math.floor(h * dpr);
      var target = Math.round((w * h) / 30000);
      if (target < 18) target = 18;
      if (target > 40) target = 40;
      if (window.innerWidth < 760 && target > 26) target = 26;
      dots = [];
      for (var n = 0; n < target; n++) {
        dots.push({
          x: Math.random(),
          y: Math.random(),
          r: (n % 6 === 0 ? 2.5 : 1.3) + Math.random() * 0.85,
          vx: (Math.random() - 0.5) * 0.000045,
          vy: -(0.000028 + Math.random() * 0.000028),
          phase: Math.random() * Math.PI * 2,
          sprite: n % 2 === 0 ? sprites.gold : sprites.ruh
        });
      }
    }

    function frame(now) {
      if (!running) return;
      var dt = last ? Math.min(34, now - last) : 16;
      last = now;
      var w = canvas.width;
      var h = canvas.height;
      ctx.clearRect(0, 0, w, h);
      for (var n = 0; n < dots.length; n++) {
        var dot = dots[n];
        dot.phase += dt * 0.0022;
        dot.x += dot.vx * dt + Math.sin(dot.phase) * 0.00001 * dt;
        dot.y += dot.vy * dt;
        if (dot.y < -0.05) dot.y = 1.05;
        if (dot.x < -0.05) dot.x = 1.05;
        if (dot.x > 1.05) dot.x = -0.05;
        var size = dot.r * 7 * dpr;
        ctx.globalAlpha = 0.5 + 0.45 * (0.5 + 0.5 * Math.sin(dot.phase));
        ctx.drawImage(dot.sprite, dot.x * w - size / 2, dot.y * h - size / 2, size, size);
      }
      ctx.globalAlpha = 1;
      rafId = window.requestAnimationFrame(frame);
    }

    function start() {
      if (running || motionQuery.matches) return;
      running = true;
      last = 0;
      rafId = window.requestAnimationFrame(frame);
    }

    function stop() {
      running = false;
      if (rafId) window.cancelAnimationFrame(rafId);
      rafId = 0;
    }

    resize();
    if (window.ResizeObserver) {
      var observer = new ResizeObserver(resize);
      observer.observe(parent);
    } else {
      window.addEventListener("resize", resize);
    }
    if (window.IntersectionObserver) {
      var visibility = new IntersectionObserver(function (entries) {
        if (entries[0].isIntersecting) start();
        else stop();
      }, { threshold: 0.04 });
      visibility.observe(parent);
    } else {
      start();
    }
    document.addEventListener("visibilitychange", function () {
      if (document.hidden) stop();
      else start();
    });
  }

  function bindChain(chain) {
    var nodes = Array.prototype.slice.call(chain.querySelectorAll(".chain-node"));
    var panels = Array.prototype.slice.call(chain.querySelectorAll(".chain-panel"));
    var fill = chain.querySelector("[data-chain-fill]");
    var rail = chain.querySelector(".chain-rail");
    var stage = chain.querySelector(".chain-stage");
    var autoMs = parseInt(chain.getAttribute("data-chain-auto") || "0", 10);
    var auto = autoMs >= 1000;
    var DURATION = auto ? autoMs : 3000;
    var index = 0;
    var reasons = {};
    var pressed = false;
    var running = false;
    var raf = 0;
    var cycleStart = 0;
    var leaveTimers = [];
    var canHover = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

    for (var i = 0; i < nodes.length; i++) {
      if (nodes[i].classList.contains("is-on")) index = i;
    }

    function reasonCount() {
      var count = 0;
      for (var key in reasons) {
        if (reasons[key]) count += 1;
      }
      return count;
    }

    function paint(progress) {
      if (!fill || !auto) return;
      var count = nodes.length;
      if (count < 2) return;
      var p = progress < 0 ? 0 : (progress > 1 ? 1 : progress);
      var from = index;
      var to = (from + 1) % count;
      if (to > from) {
        var start = from / (count - 1);
        var span = (to - from) / (count - 1);
        fill.style.insetInlineStart = (start * 100) + "%";
        fill.style.width = (span * p * 100) + "%";
      } else {
        var comet = 18;
        fill.style.width = comet + "%";
        fill.style.insetInlineStart = ((1 - p) * (100 - comet)) + "%";
      }
    }

    function pauseCycle() {
      running = false;
      if (raf) window.cancelAnimationFrame(raf);
      raf = 0;
    }

    function resumeFresh() {
      if (!auto || motionQuery.matches || reasonCount() > 0) return;
      chain.classList.remove("is-paused");
      cycleStart = window.performance.now();
      paint(0);
      if (!running) {
        running = true;
        raf = window.requestAnimationFrame(tick);
      }
    }

    function setReason(name, on) {
      var was = reasonCount() > 0;
      if (on) reasons[name] = true;
      else delete reasons[name];
      var now = reasonCount() > 0;
      chain.classList.toggle("is-paused", now);
      if (!was && now) pauseCycle();
      if (was && !now) resumeFresh();
    }

    function tick(now) {
      raf = 0;
      if (!running) return;
      var progress = (now - cycleStart) / DURATION;
      if (progress >= 1) {
        go((index + 1) % nodes.length, false);
        cycleStart = now;
        progress = 0;
      }
      paint(progress);
      if (running) raf = window.requestAnimationFrame(tick);
    }

    function clearLeaves() {
      for (var t = 0; t < leaveTimers.length; t++) window.clearTimeout(leaveTimers[t]);
      leaveTimers = [];
    }

    function go(next, fromUser) {
      var steps = (next - index + nodes.length) % nodes.length;
      if (steps !== 0) chain.setAttribute("data-dir", steps === 1 ? "forward" : "back");
      index = next;
      var id = nodes[next].getAttribute("aria-controls");
      chain.setAttribute("data-selected", id);
      clearLeaves();
      for (var n = 0; n < nodes.length; n++) {
        var on = n === next;
        nodes[n].classList.toggle("is-on", on);
        nodes[n].setAttribute("aria-selected", on ? "true" : "false");
      }
      for (var p = 0; p < panels.length; p++) {
        var panel = panels[p];
        if (panel.id === id) {
          panel.classList.add("is-on");
          panel.classList.remove("is-leaving");
          panel.removeAttribute("hidden");
          panel.style.opacity = "1";
          if (!motionQuery.matches) {
            panel.style.animation = "none";
            void panel.offsetWidth;
            panel.style.animation = "";
          }
        } else if (panel.classList.contains("is-on") || panel.classList.contains("is-leaving")) {
          panel.classList.remove("is-on");
          panel.style.opacity = "";
          if (!motionQuery.matches) {
            panel.classList.add("is-leaving");
            panel.removeAttribute("hidden");
            (function (leaving) {
              leaveTimers.push(window.setTimeout(function () {
                leaving.classList.remove("is-leaving");
                if (!leaving.classList.contains("is-on")) {
                  leaving.setAttribute("hidden", "");
                  leaving.style.opacity = "";
                } else {
                  leaving.style.opacity = "1";
                }
              }, 700));
            })(panel);
          } else {
            panel.classList.remove("is-leaving");
            panel.setAttribute("hidden", "");
          }
        } else {
          panel.classList.remove("is-leaving");
          panel.setAttribute("hidden", "");
        }
      }
      if (auto && !motionQuery.matches && fromUser && reasonCount() === 0) resumeFresh();
      else if (auto && !running) paint(0);
    }

    function pressStart() {
      if (!auto || pressed) return;
      pressed = true;
      setReason("press", true);
    }

    function pressEnd() {
      if (!pressed) return;
      pressed = false;
      setReason("press", false);
      var active = document.activeElement;
      if (active && active.matches && !active.matches(":focus-visible")) setReason("focus", false);
    }

    function inStepper(target) {
      return !!(rail && target && rail.contains(target));
    }

    function onActiveCard(target) {
      if (!stage || !target || !target.closest) return false;
      var card = target.closest(".chain-panel");
      return !!(card && card.classList.contains("is-on"));
    }

    for (var n = 0; n < nodes.length; n++) {
      (function (node) {
        node.addEventListener("click", function () {
          go(nodes.indexOf(node), true);
        });
        if (!auto) {
          node.addEventListener("pointerenter", function (event) {
            if (event.pointerType !== "mouse") return;
            go(nodes.indexOf(node), true);
          });
        }
        node.addEventListener("keydown", function (event) {
          var current = nodes.indexOf(node);
          var dir = document.documentElement.getAttribute("dir") === "rtl" ? -1 : 1;
          var next = current;
          if (event.key === "ArrowRight") next = current + dir;
          else if (event.key === "ArrowLeft") next = current - dir;
          else if (event.key === "ArrowDown") next = current + 1;
          else if (event.key === "ArrowUp") next = current - 1;
          else if (event.key === "Home") next = 0;
          else if (event.key === "End") next = nodes.length - 1;
          else return;
          event.preventDefault();
          if (next < 0) next = nodes.length - 1;
          if (next >= nodes.length) next = 0;
          go(next, true);
          nodes[next].focus();
        });
      })(nodes[n]);
    }

    if (auto && rail && stage) {
      rail.addEventListener("pointerdown", pressStart);
      stage.addEventListener("pointerdown", function (event) {
        if (onActiveCard(event.target)) pressStart();
      });
      rail.addEventListener("touchstart", pressStart, { passive: true });
      stage.addEventListener("touchstart", function (event) {
        if (onActiveCard(event.target)) pressStart();
      }, { passive: true });
      window.addEventListener("pointerup", pressEnd);
      window.addEventListener("pointercancel", pressEnd);
      window.addEventListener("touchend", pressEnd);
      window.addEventListener("touchcancel", pressEnd);
      rail.addEventListener("mouseenter", function () {
        if (canHover) setReason("hover", true);
      });
      rail.addEventListener("mouseleave", function () {
        if (canHover) setReason("hover", false);
      });
      stage.addEventListener("mouseenter", function () {
        if (canHover) setReason("card", true);
      });
      stage.addEventListener("mouseleave", function () {
        if (canHover) setReason("card", false);
      });
      chain.addEventListener("focusin", function (event) {
        if (inStepper(event.target) || onActiveCard(event.target)) setReason("focus", true);
      });
      chain.addEventListener("focusout", function (event) {
        var next = event.relatedTarget;
        if (next && (inStepper(next) || onActiveCard(next))) return;
        setReason("focus", false);
      });
      document.addEventListener("visibilitychange", function () {
        setReason("hidden", document.hidden);
      });
      if (motionQuery.addEventListener) {
        motionQuery.addEventListener("change", function () {
          if (motionQuery.matches) {
            pauseCycle();
            chain.classList.remove("is-paused");
            if (fill) {
              fill.style.insetInlineStart = "0%";
              fill.style.width = "100%";
            }
          } else if (reasonCount() === 0) {
            resumeFresh();
          }
        });
      }
    }

    if (nodes.length) go(index, false);
    if (auto && motionQuery.matches && fill) {
      fill.style.insetInlineStart = "0%";
      fill.style.width = "100%";
    }
    if (auto && !motionQuery.matches) resumeFresh();
  }
})();

(function () {
  var root = document.documentElement;
  var KEY = "biosand-theme";
  var buttons = document.querySelectorAll("[data-theme-toggle]");
  var meta = document.querySelector('meta[name="theme-color"]');

  function current() {
    return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
  }

  function apply(theme) {
    root.setAttribute("data-theme", theme);
    if (meta) meta.setAttribute("content", theme === "dark" ? "#0D0D22" : "#F7F6FF");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", theme === "dark" ? "true" : "false");
    }
  }

  apply(current());

  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener("click", function () {
      var theme = current() === "dark" ? "light" : "dark";
      apply(theme);
      try { localStorage.setItem(KEY, theme); } catch (error) {}
    });
  }

  window.addEventListener("storage", function (event) {
    if (event.key === KEY && (event.newValue === "dark" || event.newValue === "light")) {
      apply(event.newValue);
    }
  });
})();

(function () {
  var box = document.querySelector("[data-dna-lottie]");
  var nav = document.getElementById("site-nav");
  if (!box || !nav || !window.MutationObserver) return;
  var mobile = window.matchMedia("(max-width: 959px)");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var anim = null;
  var loading = false;

  function sync() {
    if (!anim) return;
    if (reduce.matches) {
      anim.goToAndStop(0, true);
      return;
    }
    if (nav.classList.contains("is-open") && mobile.matches) anim.play();
    else anim.pause();
  }

  function start() {
    if (anim || loading || !mobile.matches) return;
    loading = true;
    var script = document.createElement("script");
    script.src = box.getAttribute("data-lib");
    script.onload = function () {
      if (!window.lottie) return;
      anim = window.lottie.loadAnimation({
        container: box,
        renderer: "svg",
        loop: true,
        autoplay: false,
        path: box.getAttribute("data-src")
      });
      anim.setSpeed(0.6);
      anim.addEventListener("DOMLoaded", function () {
        box.classList.add("is-ready");
        sync();
      });
    };
    document.head.appendChild(script);
  }

  new MutationObserver(function () {
    if (nav.classList.contains("is-open")) start();
    sync();
  }).observe(nav, { attributes: true, attributeFilter: ["class"] });

  if (reduce.addEventListener) reduce.addEventListener("change", sync);
})();
