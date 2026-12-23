(() => {
  "use strict";

  const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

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

  function initActiveNavHighlight() {
    const navLinks = Array.from(document.querySelectorAll('.primary-nav a[href*="#"]'));
    if (!navLinks.length || !("IntersectionObserver" in window)) return;

    const sectionMap = new Map();
    for (const link of navLinks) {
      const hash = link.getAttribute("href").split("#")[1];
      const section = hash ? document.getElementById(hash) : null;
      if (section) sectionMap.set(section, link);
    }

    if (!sectionMap.size) return;

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          const activeLink = sectionMap.get(entry.target);
          if (!activeLink) continue;
          navLinks.forEach((link) => link.classList.remove("is-current"));
          activeLink.classList.add("is-current");
        }
      },
      { rootMargin: "-30% 0px -60% 0px", threshold: 0 }
    );

    sectionMap.forEach((_, section) => observer.observe(section));
  }

  function initCapabilities() {
    const filterButtons = Array.from(document.querySelectorAll("[data-filter]"));
    const rows = Array.from(document.querySelectorAll("[data-service-row]"));
    const serviceSelect = document.getElementById("service");

    const setRowOpen = (row, isOpen) => {
      const trigger = row.querySelector("[data-accordion-trigger]");
      const panel = row.querySelector("[data-accordion-panel]");
      if (!trigger || !panel) return;
      row.classList.toggle("is-open", isOpen);
      trigger.setAttribute("aria-expanded", String(isOpen));
      panel.hidden = !isOpen;
    };

    rows.forEach((row) => {
      const trigger = row.querySelector("[data-accordion-trigger]");
      if (!trigger) return;
      trigger.addEventListener("click", () => {
        const currentlyOpen = row.classList.contains("is-open");
        setRowOpen(row, !currentlyOpen);
      });
    });

    filterButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const filter = btn.getAttribute("data-filter");
        filterButtons.forEach((other) => {
          const active = other === btn;
          other.classList.toggle("is-active", active);
          other.setAttribute("aria-pressed", String(active));
        });

        let openedVisible = false;
        rows.forEach((row) => {
          const matches = filter === "all" || row.getAttribute("data-category") === filter;
          row.hidden = !matches;
          if (matches && !openedVisible && filter !== "all") {
            setRowOpen(row, true);
            openedVisible = true;
          }
        });
      });
    });

    document.querySelectorAll("[data-select-service]").forEach((link) => {
      link.addEventListener("click", () => {
        const slug = link.getAttribute("data-select-service");
        if (serviceSelect && slug) {
          serviceSelect.value = slug;
          serviceSelect.dispatchEvent(new Event("change"));
        }
      });
    });
  }

  function initLeaderDialog() {
    const dataNode = document.getElementById("leaders-data");
    const dialog = document.getElementById("leader-dialog");
    if (!dataNode || !dialog) return;

    let leaders = [];
    try {
      leaders = JSON.parse(dataNode.textContent || "[]");
    } catch {
      return;
    }

    const byId = new Map(leaders.map((leader) => [leader.id, leader]));
    const closeBtn = dialog.querySelector("[data-close-dialog]");
    const photo = document.getElementById("dialog-leader-photo");
    const code = document.getElementById("dialog-leader-code");
    const title = document.getElementById("dialog-leader-title");
    const name = document.getElementById("dialog-leader-name");
    const education = document.getElementById("dialog-leader-education");
    const summary = document.getElementById("dialog-leader-summary");
    const highlights = document.getElementById("dialog-leader-highlights");
    const skills = document.getElementById("dialog-leader-skills");
    const links = document.getElementById("dialog-leader-links");

    let lastTrigger = null;

    const createLinkItem = (item) => {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.className = "text-link text-link-dark";
      a.href = item.url;
      a.textContent = item.label;
      if (item.url.startsWith("http")) {
        a.target = "_blank";
        a.rel = "noopener noreferrer";
      }
      li.appendChild(a);
      return li;
    };

    const openLeader = (leaderId, triggerEl) => {
      const leader = byId.get(leaderId);
      if (!leader) return;
      lastTrigger = triggerEl;

      photo.src = `/static/${leader.image}`;
      photo.alt = leader.image_alt;
      code.textContent = leader.role_code;
      title.textContent = leader.role_title;
      name.textContent = leader.name;
      education.textContent = leader.education;
      summary.textContent = leader.summary;

      highlights.replaceChildren(
        ...leader.highlights.map((entry) => {
          const box = document.createElement("div");
          box.className = "dialog-highlight";
          const h4 = document.createElement("h4");
          h4.textContent = entry.title;
          const p = document.createElement("p");
          p.textContent = entry.detail;
          box.append(h4, p);
          return box;
        })
      );

      skills.replaceChildren(
        ...leader.skills.map((skill) => {
          const li = document.createElement("li");
          li.textContent = skill;
          return li;
        })
      );

      links.replaceChildren(...leader.links.map(createLinkItem));

      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
    };

    document.querySelectorAll("[data-open-leader]").forEach((btn) => {
      btn.addEventListener("click", () => openLeader(btn.getAttribute("data-open-leader"), btn));
    });

    if (closeBtn) {
      closeBtn.addEventListener("click", () => dialog.close());
    }

    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) {
        dialog.close();
      }
    });

    dialog.addEventListener("close", () => {
      if (lastTrigger) {
        lastTrigger.focus();
        lastTrigger = null;
      }
    });
  }

  function initInquiryForm() {
    const form = document.getElementById("inquiry-form");
    const submitBtn = document.getElementById("inquiry-submit-btn");
    const btnLabel = submitBtn ? submitBtn.querySelector(".btn-label") : null;
    const errorBanner = document.getElementById("form-error-banner");
    const successBox = document.getElementById("inquiry-success");
    const successMessage = document.getElementById("inquiry-success-message");
    const referenceEl = document.getElementById("inquiry-reference");
    const serviceLabelEl = document.getElementById("inquiry-service-label");
    const resetBtn = document.getElementById("inquiry-reset-btn");
    const messageInput = document.getElementById("message");
    const messageCount = document.getElementById("message-count");

    if (!form || !submitBtn) return;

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
      } else if (fieldName === "email") {
        if (!val) return "Please enter your email address.";
        if (!EMAIL_REGEX.test(val)) return "Please enter a valid email address.";
      } else if (fieldName === "organization") {
        if (val.length > 120) return "Organization must be 120 characters or fewer.";
      } else if (fieldName === "service") {
        if (!val) return "Please select a service area.";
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

      const payload = {
        full_name: form.elements.namedItem("full_name").value.trim(),
        email: form.elements.namedItem("email").value.trim(),
        organization: form.elements.namedItem("organization").value.trim() || null,
        service: form.elements.namedItem("service").value,
        message: form.elements.namedItem("message").value.trim(),
        website: form.elements.namedItem("website").value,
      };

      setLoading(true);
      try {
        const response = await fetch("/api/inquiries", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify(payload),
        });

        const data = await response.json().catch(() => ({}));

        if (response.status === 422 && data.field_errors) {
          let serverFirstInvalid = null;
          Object.entries(data.field_errors).forEach(([field, msg]) => {
            setFieldError(field, String(msg));
            if (!serverFirstInvalid && form.elements.namedItem(field)) {
              serverFirstInvalid = form.elements.namedItem(field);
            }
          });
          if (errorBanner) {
            errorBanner.textContent = data.detail || "Please review the highlighted fields.";
            errorBanner.hidden = false;
          }
          if (serverFirstInvalid) serverFirstInvalid.focus();
          return;
        }

        if (!response.ok) {
          throw new Error(data.detail || "Unable to submit your inquiry right now. Please try again.");
        }

        form.hidden = true;
        if (successMessage) successMessage.textContent = data.message;
        if (referenceEl) referenceEl.textContent = data.reference_id;
        if (serviceLabelEl) serviceLabelEl.textContent = data.service_label;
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

  initMobileNav();
  initActiveNavHighlight();
  initCapabilities();
  initLeaderDialog();
  initInquiryForm();
})();
