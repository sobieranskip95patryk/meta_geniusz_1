// META-GENIUSZ™ — mikrointerakcje strony (bez śledzenia, bez ciasteczek, bez bibliotek).
document.getElementById("rok").textContent = new Date().getFullYear();

// Płynne odsłanianie sekcji i kart przy przewijaniu.
const revealEls = document.querySelectorAll(".section, .card, .rule");
revealEls.forEach((el) => el.classList.add("reveal"));
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(
    (entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); }
    }),
    { threshold: 0.12 }
  );
  revealEls.forEach((el) => io.observe(el));
} else {
  revealEls.forEach((el) => el.classList.add("visible"));
}

// Poświata podążająca za kursorem na kartach projektów.
document.querySelectorAll(".card").forEach((card) => {
  card.addEventListener("pointermove", (e) => {
    const r = card.getBoundingClientRect();
    card.style.setProperty("--mx", ((e.clientX - r.left) / r.width * 100) + "%");
    card.style.setProperty("--my", ((e.clientY - r.top) / r.height * 100) + "%");
  });
});

// Mapa przestrzeni: filtrowanie gałęzi piramidy 00–05.
document.querySelectorAll(".branch-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".branch-btn").forEach((b) => b.classList.toggle("active", b === btn));
    const branch = btn.dataset.branch;
    document.querySelectorAll(".space").forEach((card) => {
      card.classList.toggle("hidden-branch", branch !== "all" && card.dataset.branch !== branch);
    });
    document.querySelectorAll("[data-branch-head]").forEach((head) => {
      head.classList.toggle("hidden-branch", branch !== "all" && head.dataset.branchHead !== branch);
    });
    document.querySelectorAll(".spaces").forEach((grid) => {
      const anyVisible = [...grid.children].some((c) => !c.classList.contains("hidden-branch"));
      grid.classList.toggle("hidden-branch", !anyVisible);
    });
  });
});
