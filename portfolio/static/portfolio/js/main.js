/**
 * Jamly Khu — Personal Portfolio Interactions
 * Vanilla JavaScript: reading progress bar, sticky header, mobile drawer,
 * scroll-spy, staggered reveal animations, copy-to-clipboard, and AJAX Django contact form.
 */

document.addEventListener("DOMContentLoaded", () => {
  initScrollProgress();
  initHeaderScroll();
  initMobileMenu();
  initScrollSpy();
  initScrollReveal();
  initCopyButtons();
  initContactForm();
});

function initScrollProgress() {
  const bar = document.getElementById("scrollProgress");
  if (!bar) return;

  const update = () => {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const progress = docHeight > 0 ? Math.min((scrollTop / docHeight) * 100, 100) : 0;
    bar.style.width = `${progress}%`;
  };

  update();
  window.addEventListener("scroll", update, { passive: true });
}

function initHeaderScroll() {
  const header = document.querySelector(".site-header");
  if (!header) return;

  const updateHeader = () => {
    header.classList.toggle("is-scrolled", window.scrollY > 18);
  };

  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

function initMobileMenu() {
  const toggle = document.getElementById("menuToggle");
  const drawer = document.getElementById("mobileDrawer");
  if (!toggle || !drawer) return;

  const setOpen = (isOpen) => {
    toggle.classList.toggle("is-open", isOpen);
    drawer.classList.toggle("is-open", isOpen);
    toggle.setAttribute("aria-expanded", String(isOpen));
    drawer.setAttribute("aria-hidden", String(!isOpen));
  };

  toggle.addEventListener("click", () => {
    const isOpen = !drawer.classList.contains("is-open");
    setOpen(isOpen);
  });

  drawer.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => setOpen(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && drawer.classList.contains("is-open")) {
      setOpen(false);
    }
  });
}

function initScrollSpy() {
  const navLinks = Array.from(document.querySelectorAll(".primary-nav .nav-link[data-section]"));
  if (!navLinks.length) return;

  const sectionIds = ["home", "about", "work", "toolkit", "contact"];
  const sections = sectionIds
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  const setActive = (activeId) => {
    navLinks.forEach((link) => {
      link.classList.toggle("active", link.dataset.section === activeId);
    });
  };

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          setActive(entry.target.id);
        }
      });
    },
    {
      rootMargin: "-35% 0px -55% 0px",
      threshold: 0,
    }
  );

  sections.forEach((section) => observer.observe(section));
}

function initScrollReveal() {
  const elements = document.querySelectorAll(".reveal");
  if (!elements.length) return;

  if (!("IntersectionObserver" in window)) {
    elements.forEach((el) => el.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          obs.unobserve(entry.target);
        }
      });
    },
    {
      threshold: 0.1,
      rootMargin: "0px 0px -30px 0px",
    }
  );

  elements.forEach((el) => observer.observe(el));
}

function initCopyButtons() {
  const buttons = document.querySelectorAll(".copy-btn[data-copy]");
  if (!buttons.length) return;

  buttons.forEach((btn) => {
    btn.addEventListener("click", async () => {
      const value = btn.getAttribute("data-copy");
      if (!value) return;

      try {
        await navigator.clipboard.writeText(value);
        btn.textContent = "Copied";
        btn.classList.add("is-copied");
        setTimeout(() => {
          btn.textContent = "Copy";
          btn.classList.remove("is-copied");
        }, 1800);
      } catch (_) {
        btn.textContent = "Copy";
      }
    });
  });
}

function initContactForm() {
  const form = document.getElementById("contactForm");
  const alertContainer = document.getElementById("formAlertContainer");
  const submitBtn = document.getElementById("submitBtn");
  if (!form || !alertContainer || !submitBtn) return;

  const btnLabel = submitBtn.querySelector(".btn-label");
  const fields = ["name", "email", "subject", "message"];

  const clearErrors = () => {
    fields.forEach((field) => {
      const group = form.querySelector(`.form-group[data-field="${field}"]`);
      const errorEl = document.getElementById(`error_${field}`);
      if (group) group.classList.remove("has-error");
      if (errorEl) errorEl.textContent = "";
    });
  };

  const showAlert = (type, text) => {
    alertContainer.innerHTML = "";
    const box = document.createElement("div");
    box.className = `form-alert form-alert--${type}`;
    box.setAttribute("role", "alert");
    box.textContent = text;
    alertContainer.appendChild(box);
  };

  fields.forEach((field) => {
    const input = document.getElementById(`id_${field}`);
    if (!input) return;
    input.addEventListener("input", () => {
      const group = form.querySelector(`.form-group[data-field="${field}"]`);
      const errorEl = document.getElementById(`error_${field}`);
      if (group) group.classList.remove("has-error");
      if (errorEl) errorEl.textContent = "";
    });
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();
    alertContainer.innerHTML = "";

    submitBtn.disabled = true;
    if (btnLabel) btnLabel.textContent = "Sending...";

    try {
      const formData = new FormData(form);
      const response = await fetch(form.getAttribute("action") || window.location.pathname, {
        method: "POST",
        headers: {
          "X-Requested-With": "XMLHttpRequest",
        },
        body: formData,
      });

      const data = await response.json();

      if (response.ok && data.success) {
        showAlert("success", data.message);
        form.reset();
      } else {
        showAlert("error", data.message || "Please check your input and try again.");
        if (data.errors) {
          Object.entries(data.errors).forEach(([field, messages]) => {
            const group = form.querySelector(`.form-group[data-field="${field}"]`);
            const errorEl = document.getElementById(`error_${field}`);
            if (group) group.classList.add("has-error");
            if (errorEl && Array.isArray(messages) && messages.length) {
              errorEl.textContent = messages[0];
            }
          });
        }
      }
    } catch (err) {
      showAlert(
        "error",
        "Unable to send your message right now. Please try again in a moment."
      );
    } finally {
      submitBtn.disabled = false;
      if (btnLabel) btnLabel.textContent = "Send Message";
    }
  });
}
