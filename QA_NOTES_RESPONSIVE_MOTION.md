# ClearDues responsive and motion update — QA notes

## Changes in this release
- Route changes reset the document scroll position to the top and disable browser scroll restoration so each page opens at its heading.
- Smooth scrolling is enabled for in-page movement, with reduced-motion preferences respected.
- Route transitions use a short, restrained entrance animation.
- Mobile navigation has accessible open/close labels, Escape-key dismissal, backdrop dismissal, and body-scroll locking while open.
- Responsive hardening added for dashboard charts, data tables, profile cards, action groups, and modal dialogs.
- Focus-visible styles and touch interaction improvements added.
- Profile avatar continues to navigate to the profile page; sign-out clears the local session identifiers.

## Checks completed in this environment
- Python backend source compile check: passed (`python -m compileall -q backend`).
- Source-level inspection of route navigation, responsive breakpoints, chart containers, and profile navigation: completed.
- ZIP archive integrity: will be checked after packaging.

## Checks not completed
- A full Next.js production build and browser/device end-to-end test were not completed. Installing frontend dependencies timed out in this environment, and no `node_modules` directory was available. Therefore this release is not represented as fully runtime-tested, and no claim is made that every backend-dependent action has been exercised against a live server.
- Validate the UI locally at desktop, tablet, and mobile widths after installing dependencies. Exercise create, upload, resolve, allocate, refresh, theme, profile, and sign-out workflows with a running backend.
