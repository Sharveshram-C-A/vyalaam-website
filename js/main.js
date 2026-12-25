(() => {
  "use strict";

  const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  const SERVICE_LABELS = {
    "website-development": "01 — Website Development",
    "business-digital-solutions": "02 — Business Digital Solutions",
    "application-development": "03 — Application Development",
    "automation-ai-solutions": "04 — Automation & AI Solutions",
    "software-maintenance": "05 — Software Maintenance & Enhancement",
    "quantum-rd": "06 — Quantum Technology & Advanced R&D",
    "general-inquiry": "General Inquiry / Partnership",
  };

  function initYear() {
    const year = String(new Date().getFullYear());
    document.querySelectorAll("[data-current-year]").forEach((el) => {
      el.textContent = year;
    });
  }

  function initMobileNav() {
    const toggle = document.querySelector("[data-menu-toggle]");
    const drawer = document.querySelector("[data-mobile-nav]");
    if (!toggle || !drawer) return;

    const setOpen = (isOpen) => {
      toggle.setAttribute("aria-expanded", String(isOpen));
      toggle.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
      drawer.hidden = !isOpen;
    };

    toggle.addEventListener("click", () => {
      const expanded = toggle.getAttribute("aria-expanded") === "true";
      setOpen(!expanded);
    });

    drawer.addEventListener("click", (event) => {
      if (event.target.closest("a")) {
        setOpen(false);
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });

    window.matchMedia("(min-width: 921px)").addEventListener("change", (event) => {
      if (event.matches) setOpen(false);
    });
  }

  function initServiceFilters() {
    const filterButtons = Array.from(document.querySelectorAll("[data-filter]"));
    const cards = Array.from(document.querySelectorAll("[data-service-card]"));
    if (!filterButtons.length || !cards.length) return;

    filterButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const filter = btn.getAttribute("data-filter");
        filterButtons.forEach((other) => {
          const active = other === btn;
          other.classList.toggle("is-active", active);
          other.setAttribute("aria-pressed", String(active));
        });

        cards.forEach((card) => {
          const matches = filter === "all" || card.getAttribute("data-category") === filter;
          card.hidden = !matches;
        });
      });
    });
  }

  function initServiceDetail() {
    const container = document.querySelector("[data-service-detail]");
    const services = window.VYALAAM_SERVICES;
    if (!container || !Array.isArray(services) || !services.length) return;

    const params = new URLSearchParams(window.location.search);
    const requestedSlug = params.get("slug");
    const idx = Math.max(
      0,
      services.findIndex((item) => item.slug === requestedSlug)
    );
    const service = services[idx];
    const prevService = services[idx > 0 ? idx - 1 : services.length - 1];
    const nextService = services[idx < services.length - 1 ? idx + 1 : 0];

    document.title = `${service.title} — Vyalaam`;
    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc) metaDesc.setAttribute("content", service.summary);

    const setText = (selector, text) => {
      const el = document.querySelector(selector);
      if (el) el.textContent = text;
    };

    setText("[data-service-breadcrumb]", service.title);
    setText("[data-service-eyebrow]", `${service.number} / ${service.categoryLabel}`);
    setText("[data-service-title]", service.title);
    setText("[data-service-summary]", service.summary);
    setText("[data-service-overview]", service.overview);

    const deliverablesEl = document.querySelector("[data-service-deliverables]");
    if (deliverablesEl) {
      deliverablesEl.replaceChildren(
        ...service.deliverables.map((item) => {
          const li = document.createElement("li");
          li.textContent = item;
          return li;
        })
      );
    }

    const stepsEl = document.querySelector("[data-service-steps]");
    if (stepsEl) {
      stepsEl.replaceChildren(
        ...service.engagementSteps.map((step, stepIndex) => {
          const li = document.createElement("li");
          const num = document.createElement("span");
          num.className = "mono-num";
          num.textContent = `0${stepIndex + 1}`;
          const text = document.createElement("span");
          text.textContent = step;
          li.append(num, text);
          return li;
        })
      );
    }

    const whoForEl = document.querySelector("[data-service-who-for]");
    if (whoForEl) {
      whoForEl.replaceChildren(
        ...service.whoFor.map((audience) => {
          const li = document.createElement("li");
          li.textContent = audience;
          return li;
        })
      );
    }

    const inquireBtn = document.querySelector("[data-service-inquire]");
    if (inquireBtn) {
      inquireBtn.href = `contact.html?service=${encodeURIComponent(service.slug)}`;
    }

    const prevLink = document.querySelector("[data-prev-service]");
    if (prevLink) {
      prevLink.href = `service.html?slug=${encodeURIComponent(prevService.slug)}`;
      const strong = prevLink.querySelector("strong");
      if (strong) strong.textContent = `${prevService.number} — ${prevService.title}`;
    }

    const nextLink = document.querySelector("[data-next-service]");
    if (nextLink) {
      nextLink.href = `service.html?slug=${encodeURIComponent(nextService.slug)}`;
      const strong = nextLink.querySelector("strong");
      if (strong) strong.textContent = `${nextService.number} — ${nextService.title}`;
    }
  }

  function generateReferenceId() {
    const now = new Date();
    const y = now.getUTCFullYear();
    const m = String(now.getUTCMonth() + 1).padStart(2, "0");
    const d = String(now.getUTCDate()).padStart(2, "0");
    const bytes = new Uint8Array(3);
    if (window.crypto && typeof window.crypto.getRandomValues === "function") {
      window.crypto.getRandomValues(bytes);
    } else {
      bytes[0] = Math.floor(Math.random() * 256);
      bytes[1] = Math.floor(Math.random() * 256);
      bytes[2] = Math.floor(Math.random() * 256);
    }
    const hex = Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("").toUpperCase();
    return `VYL-${y}${m}${d}-${hex}`;
  }

  function initInquiryForm() {
    const form = document.getElementById("inquiry-form");
    const submitBtn = document.getElementById("inquiry-submit-btn");
    const btnLabel = submitBtn ? submitBtn.querySelector(".btn-label") : null;
    const errorBanner = document.getElementById("form-error-banner");
    const successBox = document.getElementById("inquiry-success");
    const successMessage = document.getElementById("inquiry-success-message");
    const resetBtn = document.getElementById("inquiry-reset-btn");
    const messageInput = document.getElementById("message");
    const messageCount = document.getElementById("message-count");
    const serviceSelect = document.getElementById("service");

    if (!form || !submitBtn) return;

    // Pre-select service from ?service=<slug>
    const preselected = new URLSearchParams(window.location.search).get("service");
    if (serviceSelect && preselected && Object.prototype.hasOwnProperty.call(SERVICE_LABELS, preselected)) {
      serviceSelect.value = preselected;
    }

    const fieldNames = ["full_name", "email", "organization", "service", "message"];

    const setFieldError = (fieldName, message) => {
      const input = form.elements.namedItem(fieldName);
      const errorEl = document.getElementById(`error-${fieldName}`);
      if (errorEl) errorEl.textContent = message || "";
      if (input && "setAttribute" in input) {
        if (message) {
          input.setAttribute("aria-invalid", "true");
        } else {
          input.removeAttribute("aria-invalid");
        }
      }
    };

    const clearAllErrors = () => {
      fieldNames.forEach((name) => setFieldError(name, ""));
      if (errorBanner) {
        errorBanner.hidden = true;
        errorBanner.textContent = "";
      }
    };

    const setLoading = (loading) => {
      submitBtn.disabled = loading;
      submitBtn.classList.toggle("is-loading", loading);
      if (btnLabel) {
        btnLabel.textContent = loading ? "Submitting..." : "Submit inquiry";
      }
    };

    const validateField = (fieldName) => {
      const input = form.elements.namedItem(fieldName);
      if (!input) return "";
      const val = String(input.value || "").trim();

      if (fieldName === "full_name") {
        if (!val) return "Please enter your full name.";
        if (val.length < 2) return "Full name must be at least 2 characters.";
        if (val.length > 100) return "Full name must be 100 characters or fewer.";
        if (/^\d+$/.test(val.replace(/\s+/g, ""))) {
          return "Please enter a valid name using letters.";
        }
      } else if (fieldName === "email") {
        if (!val) return "Please enter your email address.";
        if (val.length > 160) return "Email address must be 160 characters or fewer.";
        if (!EMAIL_REGEX.test(val)) return "Please enter a valid email address.";
      } else if (fieldName === "organization") {
        if (val.length > 120) return "Organization must be 120 characters or fewer.";
      } else if (fieldName === "service") {
        if (!val || !Object.prototype.hasOwnProperty.call(SERVICE_LABELS, val)) {
          return "Please select a valid service area.";
        }
      } else if (fieldName === "message") {
        if (!val) return "Please tell us about your project or inquiry.";
        if (val.length < 20) return "Project details must be at least 20 characters.";
        if (val.split(/\s+/).length < 4) {
          return "Please share at least a brief sentence describing your request.";
        }
        if (val.length > 2000) return "Project details must be 2000 characters or fewer.";
      }
      return "";
    };

    fieldNames.forEach((name) => {
      const input = form.elements.namedItem(name);
      if (!input) return;
      input.addEventListener("input", () => {
        if (input.getAttribute("aria-invalid") === "true") {
          setFieldError(name, validateField(name));
        }
      });
      input.addEventListener("change", () => {
        if (input.getAttribute("aria-invalid") === "true" || name === "service") {
          setFieldError(name, validateField(name));
        }
      });
    });

    if (messageInput && messageCount) {
      const updateCount = () => {
        messageCount.textContent = `${messageInput.value.length} / 2000`;
      };
      messageInput.addEventListener("input", updateCount);
      updateCount();
    }

    if (resetBtn && successBox) {
      resetBtn.addEventListener("click", () => {
        form.reset();
        clearAllErrors();
        if (messageCount) messageCount.textContent = "0 / 2000";
        successBox.hidden = true;
        form.hidden = false;
        const firstField = form.elements.namedItem("full_name");
        if (firstField) firstField.focus();
      });
    }

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      clearAllErrors();

      let firstInvalid = null;
      fieldNames.forEach((name) => {
        const msg = validateField(name);
        if (msg) {
          setFieldError(name, msg);
          if (!firstInvalid) firstInvalid = form.elements.namedItem(name);
        }
      });

      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }

      const serviceSlug = form.elements.namedItem("service").value;
      const honeypot = form.elements.namedItem("website").value;

      // Drop bot submissions that populate the hidden honeypot field
      if (honeypot) {
        form.hidden = true;
        if (successMessage) successMessage.textContent = "Thank you. Your inquiry has been submitted.";
        if (successBox) {
          successBox.hidden = false;
          successBox.focus();
        }
        return;
      }

      const cfg = window.VYALAAM_CONFIG || {};
      const supabaseUrl = String(cfg.supabaseUrl || "").trim().replace(/\/+$/, "");
      const supabaseAnonKey = String(cfg.supabaseAnonKey || "").trim();
      const tableName = String(cfg.inquiriesTable || "inquiries").trim();

      if (!supabaseUrl || !supabaseAnonKey) {
        if (errorBanner) {
          errorBanner.textContent =
            "Supabase is not configured yet. Add your Supabase URL and anon key in js/config.js to enable inquiry submissions.";
          errorBanner.hidden = false;
        }
        return;
      }

      const referenceId = generateReferenceId();
      const record = {
        reference_id: referenceId,
        full_name: form.elements.namedItem("full_name").value.trim(),
        email: form.elements.namedItem("email").value.trim(),
        organization: form.elements.namedItem("organization").value.trim() || null,
        service: serviceSlug,
        message: form.elements.namedItem("message").value.trim(),
        submitted_at: new Date().toISOString(),
      };

      setLoading(true);
      try {
        const endpoint = `${supabaseUrl}/rest/v1/${encodeURIComponent(tableName)}`;
        const response = await fetch(endpoint, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            apikey: supabaseAnonKey,
            Authorization: `Bearer ${supabaseAnonKey}`,
            Prefer: "return=minimal",
          },
          body: JSON.stringify(record),
        });

        if (!response.ok) {
          const errBody = await response.json().catch(() => ({}));
          const detail = errBody.message || errBody.hint || "Unable to submit your inquiry right now.";
          throw new Error(detail);
        }

        form.hidden = true;
        if (successMessage) {
          successMessage.textContent =
            "Thank you for reaching out to Vyalaam. Your inquiry has been submitted.";
        }
        if (successBox) {
          successBox.hidden = false;
          successBox.focus();
        }
      } catch (err) {
        if (errorBanner) {
          errorBanner.textContent =
            err instanceof Error
              ? err.message
              : "Network error while sending your inquiry. Please try again.";
          errorBanner.hidden = false;
        }
      } finally {
        setLoading(false);
      }
    });
  }

  initYear();
  initMobileNav();
  initServiceFilters();
  initServiceDetail();
  initInquiryForm();
})();
