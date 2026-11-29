/* ==========================================================================
   Photo Framer (editor tool at /photo-framer/)

   What it does: load a photo (from this device or by address), click the
   spot that must stay visible, see it in every shape the site uses, copy the
   position for Pages CMS, and download a resized copy (or a square headshot
   crop) for photos from this device.

   WHY previews use <img> + object-fit/object-position: that's exactly how the
   site frames photos (see _includes/photo-pos.html), so the previews show
   the real result, not an approximation.

   Nothing leaves the browser. Photos loaded by address can be previewed but
   not resized: browsers block reading pixels from other websites ("tainted
   canvas"), so downloads are offered only for photos from this device.
   ========================================================================== */
(function () {
  "use strict";

  // Frame shapes, width ÷ height, measured from the live layout on 2026-11-28.
  // ⚠ If photo frame sizes change in assets/css/site.css (.hero, .card .ph,
  //   .person .photo), update these to match.
  var SHAPES = {
    banner: [
      { label: "Banner on a wide monitor", ratio: 3.06, overlay: "desktop" },
      { label: "Banner on a laptop",       ratio: 2.04, overlay: "desktop" },
      { label: "Banner on a phone",        ratio: 0.63, overlay: "phone" }
    ],
    news: [
      { label: "Lead news card, computer", ratio: 1.95 },
      { label: "Other news cards, computer", ratio: 1.44 },
      { label: "News card on a phone",     ratio: 1.60 }
    ],
    headshot: [
      { label: "Headshot", ratio: 1, circle: true }
    ]
  };
  // Longest side of the downloaded copy, per use (see EDITING.md, Photos).
  var TARGET = { banner: 2000, news: 1200, headshot: 600 };
  var JPEG_QUALITY = 0.85;

  var $ = function (id) { return document.getElementById(id); };
  var el = {
    file: $("framer-file"), drop: $("framer-drop"), urlForm: $("framer-url-form"), url: $("framer-url"),
    msg: $("framer-msg"), work: $("framer-work"), stage: $("framer-stage"), img: $("framer-img"),
    marker: $("framer-marker"), crop: $("framer-crop"), zoomRow: $("framer-zoom-row"), zoom: $("framer-zoom"),
    previews: $("framer-previews"), value: $("framer-value"), copy: $("framer-copy"), nearest: $("framer-nearest"),
    outPos: $("framer-out-position"), size: $("framer-size"), download: $("framer-download"), dlNote: $("framer-download-note")
  };
  if (!el.stage) return;

  var state = { src: null, local: false, name: "photo", bytes: 0, w: 0, h: 0, fx: 50, fy: 50, zoom: 1, mode: "banner", objectUrl: null };

  // ---------- Loading ----------
  function say(text) { el.msg.textContent = text || ""; }

  function loadSrc(src, opts) {
    var probe = new Image();
    probe.onload = function () {
      if (state.objectUrl && state.objectUrl !== src) URL.revokeObjectURL(state.objectUrl);
      state.src = src; state.local = opts.local; state.name = opts.name || "photo"; state.bytes = opts.bytes || 0;
      state.objectUrl = opts.local ? src : null;
      state.w = probe.naturalWidth; state.h = probe.naturalHeight;
      state.fx = 50; state.fy = 50; state.zoom = 1; el.zoom.value = "1";
      el.img.src = src;
      el.work.hidden = false;
      say("Loaded: " + state.w + " × " + state.h + " pixels" + (state.bytes ? ", " + mb(state.bytes) : "") + ".");
      render();
    };
    probe.onerror = function () {
      if (opts.local) URL.revokeObjectURL(src);
      say(opts.local ? "That file isn't an image this browser can open. Try a JPG or PNG."
                     : "Couldn't load that address. Make sure it's the photo itself (often ends in .jpg or .png), not a web page.");
    };
    probe.src = src;
  }

  function loadFile(f) {
    if (!f) return;
    if (!/^image\//.test(f.type)) { say("That isn't an image file."); return; }
    loadSrc(URL.createObjectURL(f), { local: true, name: f.name.replace(/\.[^.]+$/, ""), bytes: f.size });
  }

  el.file.addEventListener("change", function () { loadFile(el.file.files[0]); });
  ["dragenter", "dragover"].forEach(function (t) {
    el.drop.addEventListener(t, function (e) { e.preventDefault(); el.drop.classList.add("is-over"); });
  });
  ["dragleave", "drop"].forEach(function (t) {
    el.drop.addEventListener(t, function () { el.drop.classList.remove("is-over"); });
  });
  el.drop.addEventListener("drop", function (e) {
    e.preventDefault();
    if (e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]);
  });
  el.urlForm.addEventListener("submit", function (e) {
    e.preventDefault();
    var u = el.url.value.trim();
    if (!/^https?:\/\//.test(u)) { say("Paste a full address starting with https://"); return; }
    loadSrc(u, { local: false, name: (u.split("/").pop() || "photo").split("?")[0].replace(/\.[^.]+$/, "") });
  });

  document.querySelectorAll('input[name="framer-mode"]').forEach(function (r) {
    r.addEventListener("change", function () { state.mode = r.value; render(); });
  });

  // ---------- Choosing the spot ----------
  function setSpot(fx, fy) {
    state.fx = Math.round(Math.min(100, Math.max(0, fx)));
    state.fy = Math.round(Math.min(100, Math.max(0, fy)));
    render();
  }
  el.stage.addEventListener("click", function (e) {
    var r = el.img.getBoundingClientRect();
    if (!r.width) return;
    setSpot((e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100);
  });
  el.stage.addEventListener("keydown", function (e) {
    var step = e.shiftKey ? 10 : 2, d = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] }[e.key];
    if (!d) return;
    e.preventDefault();
    setSpot(state.fx + d[0], state.fy + d[1]);
  });
  el.zoom.addEventListener("input", function () { state.zoom = parseFloat(el.zoom.value); render(); });

  // ---------- Headshot square crop (photos from this device only) ----------
  // The square is centred on the chosen spot, sized by the zoom, and kept
  // inside the photo. Returned in the photo's own pixels.
  function headshotCrop() {
    var side = Math.min(state.w, state.h) / state.zoom;
    var cx = state.fx / 100 * state.w, cy = state.fy / 100 * state.h;
    var x = Math.min(Math.max(cx - side / 2, 0), state.w - side);
    var y = Math.min(Math.max(cy - side / 2, 0), state.h - side);
    return { x: x, y: y, side: side };
  }
  var cropMode = function () { return state.mode === "headshot" && state.local; };

  // ---------- Drawing ----------
  function position() { return state.fx + "% " + state.fy + "%"; }

  function nearestChoice() {
    var col = state.fx < 34 ? "left" : state.fx > 66 ? "right" : "center";
    var row = state.fy < 34 ? "top" : state.fy > 66 ? "bottom" : "center";
    var names = {
      "top-left": "Top left", "top-center": "Top", "top-right": "Top right",
      "center-left": "Left", "center-center": "Center", "center-right": "Right",
      "bottom-left": "Bottom left", "bottom-center": "Bottom", "bottom-right": "Bottom right"
    };
    return names[row + "-" + col];
  }

  function render() {
    if (!state.src) return;
    el.marker.style.left = state.fx + "%";
    el.marker.style.top = state.fy + "%";
    el.stage.setAttribute("aria-valuetext", "Spot at " + state.fx + "% across, " + state.fy + "% down");

    // Crop box on the photo (headshots from this device)
    el.zoomRow.hidden = !cropMode();
    el.crop.hidden = !cropMode();
    if (cropMode()) {
      var c = headshotCrop();
      el.crop.style.left = c.x / state.w * 100 + "%";
      el.crop.style.top = c.y / state.h * 100 + "%";
      el.crop.style.width = c.side / state.w * 100 + "%";
      el.crop.style.height = c.side / state.h * 100 + "%";
    }

    // Previews
    el.previews.innerHTML = "";
    SHAPES[state.mode].forEach(function (shape) {
      var fig = document.createElement("figure");
      fig.className = "framer-shape" + (shape.circle ? " is-circle" : "") + (shape.overlay ? " has-" + shape.overlay : "");
      var frame = document.createElement("div");
      frame.className = "framer-frame";
      frame.style.aspectRatio = String(shape.ratio);
      if (shape.circle && cropMode()) {
        // Show the exact square that will be downloaded
        var cv = document.createElement("canvas"), c2 = headshotCrop();
        cv.width = cv.height = 240;
        cv.getContext("2d").drawImage(el.img, c2.x, c2.y, c2.side, c2.side, 0, 0, 240, 240);
        frame.appendChild(cv);
      } else {
        var im = document.createElement("img");
        im.src = state.src; im.alt = "";
        im.style.objectPosition = position();
        frame.appendChild(im);
      }
      var cap = document.createElement("figcaption");
      cap.textContent = shape.label;
      fig.appendChild(frame); fig.appendChild(cap);
      el.previews.appendChild(fig);
    });

    // Step 5: what to paste, and the download
    el.value.value = position();
    el.nearest.textContent = nearestChoice();
    el.outPos.hidden = cropMode();       // a cropped headshot is already framed

    var t = TARGET[state.mode], big = Math.max(state.w, state.h);
    if (!state.local) {
      el.download.hidden = true;
      el.size.textContent = "";
      el.dlNote.textContent = "Downloads work for photos from this device. For this photo, paste its address into the editor's photo address box.";
    } else if (cropMode()) {
      el.download.hidden = false;
      el.download.textContent = "Download Square Headshot";
      el.size.textContent = "Saves a " + t + " × " + t + " square, cropped as shown.";
      el.dlNote.textContent = "Upload it in the editor and leave Keep in view on Center.";
    } else {
      el.download.hidden = false;
      el.download.textContent = "Download Resized Copy";
      var w = state.w, h = state.h, s = big > t ? t / big : 1;
      el.size.textContent = "This photo: " + w + " × " + h + (state.bytes ? ", " + mb(state.bytes) : "") +
        ". Resized copy: " + Math.round(w * s) + " × " + Math.round(h * s) + ".";
      el.dlNote.textContent = big <= t && state.bytes && state.bytes < 600 * 1024
        ? "Already a good size: you can upload the original as is."
        : "Upload the resized copy, then set Keep in view (or paste the exact position).";
    }
  }

  // ---------- Copy ----------
  el.copy.addEventListener("click", function () {
    var v = el.value.value;
    function done() { el.copy.textContent = "Copied"; setTimeout(function () { el.copy.textContent = "Copy"; }, 1500); }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(v).then(done, function () { el.value.select(); });
    } else { el.value.select(); try { document.execCommand("copy"); done(); } catch (e) { /* text stays selected */ } }
  });

  // ---------- Download ----------
  el.download.addEventListener("click", function () {
    if (!state.local) return;
    var canvas = document.createElement("canvas"), ctx = canvas.getContext("2d"), t = TARGET[state.mode], suffix;
    if (cropMode()) {
      var c = headshotCrop();
      canvas.width = canvas.height = t;
      ctx.drawImage(el.img, c.x, c.y, c.side, c.side, 0, 0, t, t);
      suffix = "-headshot";
    } else {
      var s = Math.min(1, t / Math.max(state.w, state.h));
      canvas.width = Math.round(state.w * s); canvas.height = Math.round(state.h * s);
      ctx.drawImage(el.img, 0, 0, canvas.width, canvas.height);
      suffix = "-" + canvas.width + "w";
    }
    canvas.toBlob(function (blob) {
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = state.name + suffix + ".jpg";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
      el.dlNote.textContent = "Saved " + a.download + " (" + mb(blob.size) + "). Upload it in the editor.";
    }, "image/jpeg", JPEG_QUALITY);
  });

  function mb(n) { return n >= 1048576 ? (n / 1048576).toFixed(1) + " MB" : Math.round(n / 1024) + " KB"; }
})();
