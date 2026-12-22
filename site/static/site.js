(function () {
  var root = document.documentElement;
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  var menus = Array.prototype.slice.call(document.querySelectorAll("details.menu"));

  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("nav--open");
      burger.setAttribute("aria-expanded", String(open));
    });
  }

  menus.forEach(function (menu) {
    menu.addEventListener("toggle", function () {
      if (!menu.open) return;
      menus.forEach(function (other) {
        if (other !== menu) other.open = false;
      });
    });
  });

  document.addEventListener("click", function (event) {
    menus.forEach(function (menu) {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    menus.forEach(function (menu) {
      if (menu.open) {
        menu.open = false;
        menu.querySelector("summary").focus();
      }
    });
  });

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
