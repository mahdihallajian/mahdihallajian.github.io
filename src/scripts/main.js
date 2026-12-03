/* Minimal progressive enhancement (~3 KB). Site remains fully usable without JS. */

(function () {
  "use strict";

  var root = document.documentElement;
  root.classList.add("js-enhanced");

  /* 1. Theme Toggle */
  var themeToggle = document.querySelector("[data-theme-toggle]");
  function syncThemeButton(theme) {
    if (!themeToggle) return;
    var isDark = theme === "dark";
    themeToggle.setAttribute("aria-pressed", String(isDark));
    themeToggle.setAttribute(
      "aria-label",
      isDark ? "Switch to light mode" : "Switch to dark mode"
    );
  }

  if (themeToggle) {
    syncThemeButton(root.getAttribute("data-theme") || "light");
    themeToggle.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      syncThemeButton(next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {
        /* Ignore storage errors in restricted browsers */
      }
    });
  }

  /* 2. Mobile Navigation Drawer */
  var navToggle = document.querySelector("[data-nav-toggle]");
  var drawer = document.getElementById("mobile-drawer");

  function setDrawerOpen(open) {
    if (!navToggle || !drawer) return;
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute(
      "aria-label",
      open ? "Close navigation menu" : "Open navigation menu"
    );
    drawer.hidden = !open;
    document.body.style.overflow = open ? "hidden" : "";
  }

  if (navToggle && drawer) {
    navToggle.addEventListener("click", function () {
      var expanded = navToggle.getAttribute("aria-expanded") === "true";
      setDrawerOpen(!expanded);
    });

    drawer.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        setDrawerOpen(false);
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && !drawer.hidden) {
        setDrawerOpen(false);
        navToggle.focus();
      }
    });
  }

  /* 3. ScrollSpy for Active Section Highlighting */
  var navLinks = Array.prototype.slice.call(
    document.querySelectorAll("[data-nav-link]")
  );
  var observedSections = Array.prototype.slice.call(
    document.querySelectorAll("main > section[id]")
  );

  if ("IntersectionObserver" in window && navLinks.length && observedSections.length) {
    var linkById = {};
    navLinks.forEach(function (link) {
      var target = link.getAttribute("data-nav-link");
      if (!linkById[target]) linkById[target] = [];
      linkById[target].push(link);
    });

    function setActiveSection(id) {
      navLinks.forEach(function (link) {
        link.classList.toggle("is-active", link.getAttribute("data-nav-link") === id);
      });
    }

    var spyObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            setActiveSection(entry.target.id);
          }
        });
      },
      { rootMargin: "-28% 0px -60% 0px", threshold: 0 }
    );

    observedSections.forEach(function (sec) {
      spyObserver.observe(sec);
    });
  }

  /* 4. Subtle Reveal Animations (Respects prefers-reduced-motion) */
  var animationsEnabled = root.getAttribute("data-animations") === "true";
  var prefersReduced =
    window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var revealNodes = Array.prototype.slice.call(
    document.querySelectorAll(".reveal")
  );

  if (revealNodes.length) {
    if (!animationsEnabled || prefersReduced || !("IntersectionObserver" in window)) {
      revealNodes.forEach(function (node) {
        node.classList.add("is-visible");
      });
    } else {
      var revealObserver = new IntersectionObserver(
        function (entries, observer) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              observer.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.08 }
      );
      revealNodes.forEach(function (node) {
        revealObserver.observe(node);
      });
    }
  }

  /* 5. Copy to Clipboard Buttons (BibTeX & Email) */
  var liveRegion = document.getElementById("aria-status");
  document.addEventListener("click", function (event) {
    var btn = event.target.closest("[data-copy-text]");
    if (!btn) return;
    var text = btn.getAttribute("data-copy-text") || "";
    if (!navigator.clipboard || !text) return;

    var labelEl = btn.querySelector("[data-copy-label]");
    var original = labelEl ? labelEl.textContent : btn.textContent;

    navigator.clipboard.writeText(text).then(function () {
      if (labelEl) {
        labelEl.textContent = "Copied";
      } else {
        btn.textContent = "Copied";
      }
      if (liveRegion) {
        liveRegion.textContent = "Copied to clipboard.";
      }
      window.setTimeout(function () {
        if (labelEl) {
          labelEl.textContent = original;
        } else {
          btn.textContent = original;
        }
      }, 1800);
    });
  });

  /* 6. Accessible Image Lightbox for Project Galleries */
  var dialog = document.getElementById("image-lightbox");
  if (dialog && typeof dialog.showModal === "function") {
    var mediaSlot = dialog.querySelector(".lightbox-dialog__media");
    var dialogCaption = dialog.querySelector(".lightbox-dialog__caption");
    var closeBtn = dialog.querySelector("[data-lightbox-close]");

    document.addEventListener("click", function (event) {
      var trigger = event.target.closest("[data-lightbox-src]");
      if (!trigger || !mediaSlot) return;
      mediaSlot.innerHTML = "";
      var img = document.createElement("img");
      img.className = "lightbox-dialog__img";
      img.src = trigger.getAttribute("data-lightbox-src");
      img.alt = trigger.getAttribute("data-lightbox-alt") || "";
      mediaSlot.appendChild(img);
      dialogCaption.textContent = trigger.getAttribute("data-lightbox-caption") || "";
      dialog.showModal();
    });

    if (closeBtn) {
      closeBtn.addEventListener("click", function () {
        dialog.close();
      });
    }

    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) {
        dialog.close();
      }
    });
  }
})();
