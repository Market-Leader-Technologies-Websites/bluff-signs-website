/* ---------- Site config ----------
   QUOTE_ENDPOINT: URL that accepts the quote form as a JSON POST (Formspree, Basin,
   a CRM webhook, your own script...). Leave empty to fall back to opening the
   visitor's email app with the request pre-written to QUOTE_EMAIL.
   SEND_PARTIAL_LEAD: when an endpoint is set, also send the contact info as soon as
   step 1 is finished, so the lead is captured even if they abandon the form. */
const QUOTE_ENDPOINT = "https://api.bookingbutler.ai/api/v1/webhooks/ab2e0d7c-eada-42c6-af4a-a9c60cc90e6f"; // Booking Butler workflow "website_quote_request" in the Bluff Signs organization
const QUOTE_EMAIL = "thomas.kennedy@marketleadertechnologies.com"; // TESTING ONLY: change back to info@bluffsigns.com before launch
const SEND_PARTIAL_LEAD = false;

/* ---------- Mobile nav ---------- */
const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".nav");
if (toggle) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open);
  });
}

/* ---------- Gallery lightbox ---------- */
const lightbox = document.querySelector(".lightbox");
if (lightbox) {
  const big = lightbox.querySelector("img");
  let opener = null;
  const close = () => {
    if (!lightbox.classList.contains("open")) return;
    lightbox.classList.remove("open");
    if (opener) opener.focus();
    opener = null;
  };
  document.querySelectorAll(".gallery button").forEach((b) => {
    b.addEventListener("click", () => {
      const img = b.querySelector("img");
      big.src = img.src; big.alt = img.alt;
      opener = b;
      lightbox.classList.add("open");
      lightbox.querySelector("button").focus();
    });
  });
  lightbox.addEventListener("click", (e) => { if (e.target !== big) close(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
}

/* ---------- Multi-step quote form ---------- */
const form = document.getElementById("quote-form");
if (form) {
  const steps = [...form.querySelectorAll(".step")];
  const prog = [...document.querySelectorAll(".progress li")];
  const donePanel = document.getElementById("quote-done");
  let current = 0;

  // Preselect a sign type when arriving from a service page (?type=...)
  const want = new URLSearchParams(location.search).get("type");
  if (want) {
    const box = form.querySelector(`input[name="sign_types"][data-key="${CSS.escape(want)}"]`);
    if (box) box.checked = true;
  }

  const show = (i) => {
    current = i;
    steps.forEach((s, n) => s.classList.toggle("active", n === i));
    prog.forEach((p, n) => {
      p.classList.toggle("active", n === i);
      p.classList.toggle("done", n < i);
      if (n === i) p.setAttribute("aria-current", "step"); else p.removeAttribute("aria-current");
    });
    const legend = steps[i].querySelector("legend");
    legend.setAttribute("tabindex", "-1");
    legend.focus({ preventScroll: true });
    form.closest(".quote-card").scrollIntoView({ block: "start", behavior: "smooth" });
  };

  const setError = (field, msg) => {
    field.classList.toggle("invalid", !!msg);
    const err = field.querySelector(".error");
    if (err) err.textContent = msg || "";
  };

  const phoneDigits = (v) => v.replace(/\D/g, "");

  const validators = [
    () => {
      let ok = true;
      const check = (id, test, msg) => {
        const el = document.getElementById(id);
        const good = test(el.value.trim());
        setError(el.closest(".field"), good ? "" : msg);
        if (!good && ok) el.focus();
        ok = ok && good;
      };
      check("q-business", (v) => v.length > 1, "Enter your business name. Personal project? Type “Personal”.");
      check("q-name", (v) => v.length > 1, "Enter the name of the person we should contact.");
      check("q-phone", (v) => phoneDigits(v).length >= 10, "Enter a 10-digit phone number.");
      check("q-email", (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v), "Enter a valid email address, like name@business.com.");
      return ok;
    },
    () => {
      const any = form.querySelectorAll('input[name="sign_types"]:checked').length > 0;
      setError(document.getElementById("types-field"), any ? "" : "Pick at least one. Choose “Not sure yet” if you want our recommendation.");
      return any;
    },
    () => {
      const picked = form.querySelector('input[name="budget"]:checked');
      setError(document.getElementById("budget-field"), picked ? "" : "Pick a budget range. “Not sure yet” is fine.");
      return !!picked;
    },
  ];

  const collect = () => {
    const fd = new FormData(form);
    return {
      business_name: fd.get("business_name").trim(),
      contact_name: fd.get("contact_name").trim(),
      phone: fd.get("phone").trim(),
      email: fd.get("email").trim(),
      preferred_contact: fd.get("preferred_contact") || "",
      sign_types: fd.getAll("sign_types"),
      budget: fd.get("budget") || "",
      timeline: fd.get("timeline") || "",
      project_location: fd.get("project_location").trim(),
      artwork: fd.get("artwork") || "",
      details: fd.get("details").trim(),
    };
  };

  const asText = (d) => {
    const contact = [
      `Business: ${d.business_name}`,
      `Contact: ${d.contact_name}`,
      `Phone: ${d.phone}`,
      `Email: ${d.email}`,
      d.preferred_contact && `Prefers: ${d.preferred_contact}`,
    ].filter(Boolean);
    const project = [
      `Signage: ${d.sign_types.join(", ")}`,
      `Budget: ${d.budget}`,
      d.timeline && `Timeline: ${d.timeline}`,
      d.project_location && `Project location: ${d.project_location}`,
      d.artwork && `Artwork: ${d.artwork}`,
    ].filter(Boolean);
    const blocks = [contact.join("\n"), project.join("\n")];
    if (d.details) blocks.push(`Details:\n${d.details}`);
    return blocks.join("\n\n");
  };

  const post = (payload) => fetch(QUOTE_ENDPOINT, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify(payload),
  });

  form.querySelectorAll("[data-next]").forEach((b) => b.addEventListener("click", () => {
    if (!validators[current]()) return;
    if (current === 0 && QUOTE_ENDPOINT && SEND_PARTIAL_LEAD && !form.querySelector('input[name="website"]').value) {
      const d = collect();
      post({ partial: true, business_name: d.business_name, contact_name: d.contact_name, phone: d.phone, email: d.email }).catch(() => {});
    }
    show(current + 1);
  }));
  form.querySelectorAll("[data-back]").forEach((b) => b.addEventListener("click", () => show(current - 1)));

  // "Not sure yet" and specific sign types are mutually exclusive
  form.querySelectorAll('input[name="sign_types"]').forEach((box) => box.addEventListener("change", () => {
    const unsure = form.querySelector('input[data-key="unsure"]');
    if (box === unsure && box.checked) form.querySelectorAll('input[name="sign_types"]').forEach((b) => { if (b !== unsure) b.checked = false; });
    else if (box.checked) unsure.checked = false;
  }));

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (current < steps.length - 1) { if (validators[current]()) show(current + 1); return; }
    if (!validators[current]()) return;
    if (form.querySelector('input[name="website"]').value) return; // honeypot
    const data = collect();
    const text = asText(data);
    const btn = form.querySelector('button[type="submit"]');
    const status = document.getElementById("submit-status");
    const finish = (headline, note) => {
      form.hidden = true;
      document.querySelector(".progress").hidden = true;
      document.getElementById("done-headline").textContent = headline;
      document.getElementById("done-note").textContent = note;
      document.getElementById("done-summary").textContent = text;
      donePanel.classList.add("active");
      donePanel.querySelector("h2").focus();
    };

    if (QUOTE_ENDPOINT) {
      btn.disabled = true; status.textContent = "Sending…";
      try {
        const res = await post({ ...data, sign_types: data.sign_types.join(", "), _subject: `Quote request: ${data.business_name}` });
        if (!res.ok) throw new Error(res.status);
        finish(`Thanks, ${data.contact_name.split(" ")[0]}. We have your request.`, "Someone from the Bluff Signs team will contact you within one business day.");
      } catch (err) {
        btn.disabled = false;
        status.textContent = "We couldn’t send your request. Check your connection and try again, or call (573) 785-8040.";
      }
    } else {
      const href = `mailto:${QUOTE_EMAIL}?subject=${encodeURIComponent("Quote request: " + data.business_name)}&body=${encodeURIComponent(text)}`;
      location.href = href;
      finish("One more step: press send.", "Your email app should have opened with your request already written. Press send to get it to us. If nothing opened, call (573) 785-8040 or email " + QUOTE_EMAIL + " with the details below.");
    }
  });
}
