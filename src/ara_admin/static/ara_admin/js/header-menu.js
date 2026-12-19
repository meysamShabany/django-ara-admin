
document.addEventListener("DOMContentLoaded", () => {
    const header = document.querySelector("#header");
    const branding = document.querySelector("#branding");
    const siteName = document.querySelector("#site-name");
    const userTools = document.querySelector("#user-tools");
    const menu = document.querySelector("#ara-admin-menu");
    const toggle = userTools?.querySelector(".ara-menu-toggle");

    if (!header || !branding || !siteName || !userTools || !menu || !toggle) {
        return;
    }

    const closeMenu = () => {
        userTools.classList.remove("ara-menu-open");
        toggle.setAttribute("aria-expanded", "false");
    };

    const updateLayout = () => {
        const wasCollapsed = userTools.classList.contains("ara-menu-collapsed");
        const wasOpen = userTools.classList.contains("ara-menu-open");

        userTools.classList.remove("ara-menu-collapsed", "ara-menu-open");

        const headerStyle = window.getComputedStyle(header);
        const horizontalPadding =
            parseFloat(headerStyle.paddingLeft) +
            parseFloat(headerStyle.paddingRight);

        const headerWidth = header.clientWidth;
        const siteWidth = siteName.getBoundingClientRect().width;
        const toolsWidth = menu.scrollWidth;
        const gap = 24;

        const requiredWidth = siteWidth + toolsWidth + gap + horizontalPadding;
        const hasEnoughSpace = requiredWidth <= headerWidth;

        userTools.classList.toggle("ara-menu-collapsed", !hasEnoughSpace);

        if (!hasEnoughSpace && wasOpen) {
            userTools.classList.add("ara-menu-open");
        } else {
            closeMenu();
        }
    };

    toggle.addEventListener("click", () => {
        const isOpen = userTools.classList.toggle("ara-menu-open");
        toggle.setAttribute("aria-expanded", String(isOpen));
    });

    document.addEventListener("click", (event) => {
        if (!userTools.contains(event.target)) {
            closeMenu();
        }
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            closeMenu();
        }
    });

    if ("ResizeObserver" in window) {
        const observer = new ResizeObserver(updateLayout);
        observer.observe(header);
        observer.observe(branding);
        observer.observe(menu);
    } else {
        window.addEventListener("resize", updateLayout);
    }

    if (document.fonts?.ready) {
        document.fonts.ready.then(updateLayout);
    }

    updateLayout();
});
