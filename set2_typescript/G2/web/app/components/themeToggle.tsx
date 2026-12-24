"use client";

import { useSyncExternalStore } from "react";

const storageKey = "theme";

const subscribe = (callback: () => void) => {
  const media = window.matchMedia("(prefers-color-scheme: dark)");
  const applyTheme = () => {
    let saved: string | null = null;
    try {
      saved = localStorage.getItem(storageKey);
    } catch {}
    document.documentElement.classList.toggle(
      "dark",
      saved === "dark" || (saved !== "light" && media.matches),
    );
  };
  const observer = new MutationObserver(callback);
  observer.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["class"],
  });
  media.addEventListener("change", applyTheme);
  window.addEventListener("storage", applyTheme);
  return () => {
    observer.disconnect();
    media.removeEventListener("change", applyTheme);
    window.removeEventListener("storage", applyTheme);
  };
};

export function ThemeToggle() {
  const isDark = useSyncExternalStore(
    subscribe,
    () => document.documentElement.classList.contains("dark"),
    () => false,
  );

  return (
    <button
      type="button"
      role="switch"
      aria-checked={isDark}
      aria-label="Tema scuro"
      onClick={() => {
        const next = !document.documentElement.classList.contains("dark");
        document.documentElement.classList.toggle("dark", next);
        try {
          localStorage.setItem(storageKey, next ? "dark" : "light");
        } catch {}
      }}
      className="glass focusRing relative inline-flex h-7 w-12 shrink-0 cursor-pointer items-center rounded-full"
    >
      <span className="pointer-events-none absolute left-0.5 flex h-5 w-5 items-center justify-center rounded-full bg-white text-zinc-900 shadow ring-1 ring-black/20 transition-transform dark:translate-x-5 dark:bg-zinc-950 dark:text-zinc-100 dark:ring-white/20">
        <svg
          viewBox="0 0 24 24"
          width="12"
          height="12"
          fill="none"
          stroke="currentColor"
          strokeWidth="2.5"
          strokeLinecap="round"
          strokeLinejoin="round"
          aria-hidden="true"
          className="dark:hidden"
        >
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
        </svg>
        <svg
          viewBox="0 0 24 24"
          width="12"
          height="12"
          fill="currentColor"
          aria-hidden="true"
          className="hidden dark:block"
        >
          <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
        </svg>
      </span>
    </button>
  );
}
