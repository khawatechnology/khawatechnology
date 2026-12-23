(function () {
  var root = document.documentElement;
  var toggle = document.getElementById("notes-toggle");
  if (toggle) {
    var key = "khawa-apercu-consignes";
    var apply = function (on) {
      root.classList.toggle("show-notes", on);
      toggle.setAttribute("aria-pressed", String(on));
    };
    apply(localStorage.getItem(key) === "1");
    toggle.addEventListener("click", function () {
      var on = !root.classList.contains("show-notes");
      localStorage.setItem(key, on ? "1" : "0");
      apply(on);
    });
  }
})();
