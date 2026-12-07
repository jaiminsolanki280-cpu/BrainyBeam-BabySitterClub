(() => {
    const motionReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const revealItems = document.querySelectorAll(".reveal");

    if (!motionReduced && "IntersectionObserver" in window && revealItems.length) {
        revealItems.forEach((item) => {
            const siblings = Array.from(item.parentElement.children).filter((child) => child.classList.contains("reveal"));
            const index = siblings.indexOf(item);
            item.style.setProperty("--reveal-delay", `${Math.min(index, 3) * 90}ms`);
        });

        document.documentElement.classList.add("js-ready");
        const observer = new IntersectionObserver((entries, currentObserver) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    currentObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.14 });

        revealItems.forEach((item) => observer.observe(item));
    }

    const heroArt = document.querySelector(".hero-art");
    if (!motionReduced && heroArt && window.matchMedia("(pointer: fine)").matches) {
        heroArt.addEventListener("pointermove", (event) => {
            const bounds = heroArt.getBoundingClientRect();
            const horizontal = (event.clientX - bounds.left) / bounds.width - 0.5;
            const vertical = (event.clientY - bounds.top) / bounds.height - 0.5;

            heroArt.style.setProperty("--pointer-x", `${Math.round(horizontal * 14)}px`);
            heroArt.style.setProperty("--pointer-y", `${Math.round(vertical * 14)}px`);
        });

        heroArt.addEventListener("pointerleave", () => {
            heroArt.style.setProperty("--pointer-x", "0px");
            heroArt.style.setProperty("--pointer-y", "0px");
        });
    }

    const menuToggle = document.querySelector(".nav-toggle");
    const menu = document.querySelector(".nav-menu");

    if (menuToggle && menu) {
        const closeMenu = () => {
            menu.classList.remove("is-open");
            menuToggle.setAttribute("aria-expanded", "false");
            menuToggle.setAttribute("aria-label", "Open navigation");
        };

        menuToggle.addEventListener("click", () => {
            const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
            menuToggle.setAttribute("aria-expanded", String(!isOpen));
            menuToggle.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
            menu.classList.toggle("is-open", !isOpen);
        });

        menu.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
        document.addEventListener("keydown", (event) => {
            if (event.key === "Escape") closeMenu();
        });
    }

    document.querySelectorAll("[data-password-toggle]").forEach((button) => {
        button.addEventListener("click", () => {
            const field = document.getElementById(button.dataset.passwordToggle);
            if (!field) return;

            const showPassword = field.type === "password";
            field.type = showPassword ? "text" : "password";
            button.textContent = showPassword ? "Hide" : "Show";
            button.setAttribute("aria-label", showPassword ? "Hide password" : "Show password");
            button.setAttribute("aria-pressed", String(showPassword));
        });
    });
})();
