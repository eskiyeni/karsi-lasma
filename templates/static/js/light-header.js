let lastScrollY = window.scrollY;
const header = document.querySelector("header");

window.addEventListener("scroll", () => {
  if (window.scrollY < lastScrollY) {
    header.classList.remove("hide");
  } else {
    header.classList.add("hide");
  }
  lastScrollY = window.scrollY;
});
