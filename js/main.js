/* Bakersfield Scuba Center — the one script.
   The site works without it; this only adds conveniences. */

/* ===================== SETTINGS — edit these ===================== */
var SETTINGS = {
  // Google Calendar for "Upcoming Courses & Events" on the home page.
  // The shop calendar (bakersfieldscuba@gmail.com). Anything added there shows up on the site.
  // In Google Calendar: Settings > (your calendar) > "Integrate calendar" > Calendar ID.
  // The calendar must be public ("Make available to public").
  // Example: "abc123@group.calendar.google.com"
  googleCalendarId: "bakersfieldscuba@gmail.com",

  // Where the contact form sends messages. Leave "" to open the visitor's
  // email app with the message pre-filled (works on any host, no account).
  // To receive form posts directly, create a free form at formspree.io and
  // paste its URL here, e.g. "https://formspree.io/f/abcdwxyz".
  formEndpoint: "",

  shopEmail: "bakersfieldscuba@gmail.com",
  timeZone: "America/Los_Angeles"
};
/* ================================================================= */

(function () {
  "use strict";

  /* ---- Mobile menu ---- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---- Dropdowns: only one open at a time; close on outside click / Esc ---- */
  var menus = document.querySelectorAll(".site-nav details");
  function closeMenus(except) {
    menus.forEach(function (d) { if (d !== except) d.removeAttribute("open"); });
  }
  menus.forEach(function (d) {
    d.addEventListener("toggle", function () { if (d.open) closeMenus(d); });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".site-nav details")) closeMenus(null);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      closeMenus(null);
      if (nav && nav.classList.contains("open")) { nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); toggle.focus(); }
    }
  });

  /* ---- Highlight today in any hours table ---- */
  try {
    var day = new Intl.DateTimeFormat("en-US", { weekday: "short", timeZone: SETTINGS.timeZone }).format(new Date());
    document.querySelectorAll('.hours tr[data-day="' + day + '"]').forEach(function (tr) { tr.classList.add("today"); });
  } catch (e) { /* old browser: skip */ }

  /* ---- Click-to-play YouTube (no YouTube code loads until clicked) ---- */
  document.querySelectorAll("a.video[data-yt]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + a.getAttribute("data-yt") + "?autoplay=1&rel=0";
      f.title = a.getAttribute("aria-label") || "Video";
      f.allow = "accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      var box = document.createElement("div");
      box.className = "video playing";
      box.appendChild(f);
      a.parentNode.replaceChild(box, a);
    });
  });

  /* ---- Google Calendar embed ---- */
  var cal = document.getElementById("events-calendar");
  if (cal && SETTINGS.googleCalendarId) {
    var src = "https://calendar.google.com/calendar/embed?src=" + encodeURIComponent(SETTINGS.googleCalendarId) +
      "&ctz=" + encodeURIComponent(SETTINGS.timeZone) +
      "&mode=" + (window.innerWidth < 720 ? "AGENDA" : "MONTH") +
      "&showPrint=0&showTabs=1&showCalendars=0&showTz=0";
    cal.innerHTML = '<div class="calendar-embed"><iframe loading="lazy" title="Bakersfield Scuba Center class and event calendar" src="' + src + '"></iframe></div>';
  }

  /* ---- Contact form ---- */
  var form = document.querySelector("form.contact-form");
  if (form) {
    var status = form.querySelector(".form-status");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector(".hp input").value) return; // spam bot
      var data = new FormData(form);
      var say = function (msg, ok) { status.textContent = msg; status.className = "form-status " + (ok ? "ok" : "err"); };

      if (!SETTINGS.formEndpoint) {
        var body = "Name: " + data.get("name") + "\nEmail: " + data.get("email") +
          "\nPhone: " + (data.get("phone") || "") + "\nInterested in: " + (data.get("interest") || "") +
          "\n\n" + (data.get("message") || "");
        window.location.href = "mailto:" + SETTINGS.shopEmail +
          "?subject=" + encodeURIComponent("Website inquiry: " + (data.get("interest") || "General question")) +
          "&body=" + encodeURIComponent(body);
        say("Opening your email app… If nothing happens, email us at " + SETTINGS.shopEmail + " or call (661) 324-3337.", true);
        return;
      }
      say("Sending…", true);
      fetch(SETTINGS.formEndpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.reset();
          say("Thanks! Your message was sent. We'll get back to you soon.", true);
        })
        .catch(function () {
          say("Sorry, that didn't go through. Please call (661) 324-3337 or email " + SETTINGS.shopEmail + ".", false);
        });
    });
  }
})();
