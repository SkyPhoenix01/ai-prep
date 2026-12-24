"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { ThemeToggle } from "./themeToggle";

export function Header() {
  const pathname = usePathname();

  return (
    <header className="sticky top-0 z-10 px-4 pt-4">
      <div className="glass mx-auto flex h-14 w-full max-w-5xl items-center justify-between rounded-full px-6">
        <nav className="flex items-center gap-6 text-sm tracking-tight">
          <Link
            href="/"
            aria-current={pathname === "/" ? "page" : undefined}
            className="focusRing rounded-full text-muted transition-colors hover:text-foreground aria-[current=page]:font-semibold aria-[current=page]:text-foreground"
          >
            Home
          </Link>
          <Link
            href="/ciao"
            aria-current={pathname === "/ciao" ? "page" : undefined}
            className="focusRing rounded-full text-muted transition-colors hover:text-foreground aria-[current=page]:font-semibold aria-[current=page]:text-foreground"
          >
            Ciao
          </Link>
        </nav>
        <ThemeToggle />
      </div>
    </header>
  );
}
