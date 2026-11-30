/* Events Calendar (/events/) */
(function () {
  var list = document.querySelector('.ev-list');
  if (!list) return;

  var items = Array.prototype.slice.call(list.querySelectorAll('.ev'));
  var months = Array.prototype.slice.call(list.querySelectorAll('.ev-month'));
  var chips = Array.prototype.slice.call(list.querySelectorAll('.ev-chip'));
  var empty = list.querySelector('.ev-empty');
  var stale = list.querySelector('.ev-stale');
  var filters = list.querySelector('.ev-filters');

  var now = Date.now();
  items = items.filter(function (li) {
    var end = Date.parse(li.getAttribute('data-end'));
    if (end && end < now) {
      li.remove();
      return false;
    }
    return true;
  });

  Array.prototype.forEach.call(document.querySelectorAll('.ev-hl'), function (a) {
    if (!document.getElementById(a.getAttribute('href').slice(1))) a.remove();
  });
  var hl = document.querySelector('.ev-highlights');
  if (hl && !hl.querySelector('.ev-hl')) hl.hidden = true;

  var valid = chips.map(function (c) { return c.getAttribute('data-filter'); });

  function apply(key, fromClick) {
    if (valid.indexOf(key) < 0) key = 'all';
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', c.getAttribute('data-filter') === key ? 'true' : 'false');
    });
    items.forEach(function (li) {
      li.hidden = key !== 'all' && li.getAttribute('data-cat') !== key;
    });

    var shown = 0;
    months.forEach(function (m) {
      var n = m.querySelectorAll('.ev:not([hidden])').length;
      m.hidden = n === 0;
      shown += n;
    });

    var allGone = items.length === 0;
    if (stale) stale.hidden = !allGone;
    if (empty) empty.hidden = shown > 0 || allGone;
    if (fromClick) {
      history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key);
    }
  }

  list.addEventListener('click', function (e) {
    var b = e.target.closest('[data-filter]');
    if (b) apply(b.getAttribute('data-filter'), true);
  });

  var start = location.hash.slice(1);
  if (filters) filters.hidden = false;
  apply(valid.indexOf(start) >= 0 ? start : 'all', false);

  window.addEventListener('hashchange', function () {
    var h = location.hash.slice(1);
    if (valid.indexOf(h) >= 0) apply(h, false);
  });
})();
