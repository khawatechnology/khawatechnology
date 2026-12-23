(function () {
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  var header = document.querySelector(".header");
  var menus = Array.prototype.slice.call(document.querySelectorAll("details.menu"));
  var desktop = window.matchMedia("(min-width: 62rem)");

  function showNav(open) {
    nav.classList.toggle("nav--open", open);
    header.classList.toggle("header--open", open);
    burger.setAttribute("aria-expanded", String(open));
  }

  function navIsOpen() {
    return nav.classList.contains("nav--open");
  }

  burger.addEventListener("click", function () {
    showNav(!navIsOpen());
  });

  menus.forEach(function (menu) {
    menu.addEventListener("toggle", function () {
      if (!menu.open) return;
      menus.forEach(function (other) {
        if (other !== menu) other.open = false;
      });
    });
    menu.addEventListener("focusout", function (event) {
      if (desktop.matches && event.relatedTarget && !menu.contains(event.relatedTarget)) menu.open = false;
    });
  });

  document.addEventListener("click", function (event) {
    menus.forEach(function (menu) {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    var open = menus.find(function (menu) {
      return menu.open;
    });
    if (open) {
      open.open = false;
      open.querySelector("summary").focus();
    } else if (navIsOpen()) {
      showNav(false);
      burger.focus();
    }
  });
})();
