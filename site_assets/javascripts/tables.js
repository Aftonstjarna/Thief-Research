(function () {
  var SKIP_FIRST_HEADERS = new Set([
    "at a glance",
    "quick reference",
    "property",
    "field",
  ]);

  var EMPTY_VALUES = new Set(["", "-", "—", "none", "n/a"]);

  function parseT2Number(text) {
    var cleaned = text.trim();
    if (EMPTY_VALUES.has(cleaned.toLowerCase())) {
      return null;
    }
    var range = cleaned.match(/^#?([+-]?\d[\d,]*(?:\.\d+)?)\s*[–-]\s*#?([+-]?\d[\d,]*(?:\.\d+)?)$/);
    if (range) {
      var first = parseFloat(range[1].replace(/,/g, ""));
      var second = parseFloat(range[2].replace(/,/g, ""));
      if (!Number.isNaN(first) && !Number.isNaN(second)) {
        return [first, second];
      }
    }
    var single = cleaned.match(/^#?([+-]?\d[\d,]*(?:\.\d+)?)(?:\s*g)?$/i);
    if (single) {
      var val = parseFloat(single[1].replace(/,/g, ""));
      if (!Number.isNaN(val)) {
        return [val, 0];
      }
    }
    return null;
  }

  function registerParser() {
    if (typeof Tablesort === "undefined" || Tablesort._t2NumberRegistered) {
      return;
    }
    Tablesort._t2NumberRegistered = true;
    Tablesort.extend(
      "t2-number",
      function (item) {
        return parseT2Number(item) !== null;
      },
      function (a, b) {
        var pa = parseT2Number(a);
        var pb = parseT2Number(b);
        if (pa === null && pb === null) return 0;
        if (pa === null) return 1;
        if (pb === null) return -1;
        if (pa[0] !== pb[0]) return pa[0] - pb[0];
        return pa[1] - pb[1];
      }
    );
  }

  function initSortableTables() {
    if (typeof Tablesort === "undefined") {
      return;
    }
    registerParser();
    var tables = document.querySelectorAll("article table:not([class])");
    tables.forEach(function (table) {
      if (table.dataset.sortableInit === "1") {
        return;
      }
      var thead = table.querySelector("thead");
      var tbody = table.querySelector("tbody");
      if (!thead || !tbody) {
        return;
      }
      var rows = tbody.querySelectorAll("tr");
      if (rows.length < 2) {
        return;
      }
      var headers = thead.querySelectorAll("th");
      if (!headers.length) {
        return;
      }
      var firstText = headers[0].textContent.trim().toLowerCase();
      if (SKIP_FIRST_HEADERS.has(firstText)) {
        return;
      }
      headers.forEach(function (th) {
        th.setAttribute("role", "columnheader");
      });
      table.dataset.sortableInit = "1";
      new Tablesort(table);
    });
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(initSortableTables);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initSortableTables);
  } else {
    initSortableTables();
  }
})();
