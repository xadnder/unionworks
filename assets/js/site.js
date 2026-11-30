/* Navigation and click-to-play video enhancements */
(function () {
  "use strict";

  document.querySelectorAll("nav.nav").forEach(function (nav) {
    nav.addEventListener("toggle", function (e) {
      if (!e.target.open) return;
      nav.querySelectorAll("details[open]").forEach(function (d) {
        if (d !== e.target) d.open = false;
      });
    }, true);
  });

  document.addEventListener("click", function (e) {
    document.querySelectorAll(".desktop-nav details[open]").forEach(function (d) {
      if (!d.contains(e.target)) d.open = false;
    });
  });

  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    document.querySelectorAll("details[open]").forEach(function (d) { d.open = false; });
  });

  var toggle = document.querySelector(".menu-toggle");
  if (toggle) {
    toggle.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function () { toggle.open = false; });
    });
  }

  document.querySelectorAll("a[data-video-id]").forEach(function (link) {
    link.addEventListener("click", function (e) {
      var id = link.getAttribute("data-video-id");
      if (!/^[A-Za-z0-9_-]{6,20}$/.test(id)) return;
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
