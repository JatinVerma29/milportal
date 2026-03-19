document.addEventListener("DOMContentLoaded", () => {
  const toggleBtn = document.getElementById("toggleSpecs");
  const specBlock = document.getElementById("specBlock");

  if (toggleBtn && specBlock) {
    toggleBtn.addEventListener("click", () => {
      const isHidden = specBlock.classList.toggle("hidden");
      toggleBtn.textContent = isHidden ? "Show Specifications" : "Hide Specifications";
      toggleBtn.setAttribute("aria-expanded", !isHidden);
    });
  }
});
