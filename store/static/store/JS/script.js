// --- HAMBURGER MENU TOGGLE ---
document.addEventListener("DOMContentLoaded", () => {
  const hamburger = document.getElementById("hamburger");
  const navbar = document.getElementById("navbar");

  hamburger.addEventListener("click", () => {
    navbar.classList.toggle("active");
  });
});

setTimeout(function() {
        let box = document.getElementById("message-box");
        if (box) {
            box.style.transition = "opacity 0.5s ease";
            box.style.opacity = "0";

            setTimeout(() => box.remove(), 500);
        }
    }, 2000);