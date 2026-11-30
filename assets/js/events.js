/* Events Calendar (/events/). Optional extras; the page works without this.
 *
 * 1. Hides events that have already ended today. The list is rebuilt every
 *    hour, but an 8 AM meeting would otherwise still show at 3 PM.
 * 2. Filter buttons (Steward Councils, Committees…). The chosen filter goes in
 *    the address (#steward-councils) so a filtered view can be shared or
 *    bookmarked.
 * 3. Hides any month left with nothing to show, and says so if a filter
 *    empties the whole list.
 */
(function () {
  var list = document.querySelector('.ev-list');
  if (!list) return;

  var items = Array.prototype.slice.call(list.querySelectorAll('.ev'));
  var months = Array.prototype.slice.call(list.querySelectorAll('.ev-month'));
  var chips = Array.prototype.slice.call(list.querySelectorAll('.ev-chip'));
  var empty = list.querySelector('.ev-empty');
  var stale = list.querySelector('.ev-stale');
  var filters = list.querySelector('.ev-filters');

  // 1. Past events
  var now = Date.now();
  items = items.filter(function (li) {
    var end = Date.parse(li.getAttribute('data-end'));
    if (end && end < now) {
      li.remove();
      return false;
    }
    return true;
  });
  // Spotlight cards that point at an event that just ended
  Array.prototype.forEach.call(document.querySelectorAll('.ev-hl'), function (a) {
    if (!document.getElementById(a.getAttribute('href').slice(1))) a.remove();
  });
  var hl = document.querySelector('.ev-highlights');
  if (hl && !hl.querySelector('.ev-hl')) hl.hidden = true;

  // 2. Filters
  var valid = chips.map(function (c) { return c.getAttribute('data-filter'); });

  function apply(key, fromClick) {
    if (valid.indexOf(key) < 0) key = 'all';
    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', c.getAttribute('data-filter') === key ? 'true' : 'false');
    });
    items.forEach(function (li) {
      li.hidden = key !== 'all' && li.getAttribute('data-cat') !== key;
    });
    // 3. Empty months, empty list
    var shown = 0;
    months.forEach(function (m) {
      var n = m.querySelectorAll('.ev:not([hidden])').length;
      m.hidden = n === 0;
      shown += n;
    });
    // Nothing left even on "All" means every event in the file has passed:
    // the hourly update must have stopped. Say so and point to Google.
    var allGone = items.length === 0;
    if (stale) stale.hidden = !allGone;
    if (empty) empty.hidden = shown > 0 || allGone;
    if (fromClick) {
      // replaceState: filtering shouldn't fill the Back button's history
      history.replaceState(null, '', key === 'all' ? location.pathname : '#' + key);
    }
  }

  list.addEventListener('click', function (e) {
    var b = e.target.closest('[data-filter]');
    if (b) apply(b.getAttribute('data-filter'), true);
  });

  // An address ending in an event's id (#…-20261217) means "jump to that event",
  // not a filter, so only treat the hash as a filter if it names one.
  var start = location.hash.slice(1);
  if (filters) filters.hidden = false;
  apply(valid.indexOf(start) >= 0 ? start : 'all', false);
  // A link to another filter on this same page (#committees) changes only the hash
  window.addEventListener('hashchange', function () {
    var h = location.hash.slice(1);
    if (valid.indexOf(h) >= 0) apply(h, false);
  });
})();
