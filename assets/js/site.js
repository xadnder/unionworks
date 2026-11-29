/* ==========================================================================
   OFNHP site: small menu niceties, plus click-to-play videos.
   The menus already work with no script (<details>/<summary>). This only adds:
     - one dropdown open at a time,
     - close on Escape or a click outside,
     - close the phone menu after following an in-page link,
     - click-to-play videos (see the bottom of this file).
   ========================================================================== */
(function () {
  "use strict";

  // One dropdown open at a time, per menu.
  document.querySelectorAll("nav.nav").forEach(function (nav) {
    nav.addEventListener("toggle", function (e) {
      if (!e.target.open) return;
      nav.querySelectorAll("details[open]").forEach(function (d) {
        if (d !== e.target) d.open = false;
      });
    }, true); // "toggle" doesn't bubble, so listen in the capture phase
  });

  // Click outside a desktop dropdown closes it.
  document.addEventListener("click", function (e) {
    document.querySelectorAll(".desktop-nav details[open]").forEach(function (d) {
      if (!d.contains(e.target)) d.open = false;
    });
  });

  // Escape closes everything.
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    document.querySelectorAll("details[open]").forEach(function (d) { d.open = false; });
  });

  // Phone menu: following an in-page link (#…) closes the menu.
  var toggle = document.querySelector(".menu-toggle");
  if (toggle) {
    toggle.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function () { toggle.open = false; });
    });
  }

  // Click-to-play videos (New Employee Orientation).
  // WHY: an embedded YouTube player contacts Google as soon as the page loads,
  // even if nobody watches. The page shows a plain button instead and loads the
  // player (privacy-enhanced youtube-nocookie.com) only when someone clicks.
  // Without JavaScript, the button is an ordinary link to the video on YouTube.
  document.querySelectorAll("a[data-video-id]").forEach(function (link) {
    link.addEventListener("click", function (e) {
      var id = link.getAttribute("data-video-id");
      if (!/^[A-Za-z0-9_-]{6,20}$/.test(id)) return; // unexpected ID: just follow the link
      e.preventDefault();
      var frame = document.createElement("iframe");
      frame.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
      frame.title = link.getAttribute("data-video-title") || "Video";
      frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      frame.allowFullscreen = true;
      link.replaceWith(frame);
      frame.focus();
    });
  });
})();
