---
name: "ClearDues — Editorial Fintech Design System"
description: "A high-contrast, editorial fintech design system pairing deep charcoal dark surfaces and crisp light workspaces with a luminous mint-green accent for MSME invoice evidence and acceptance intelligence."
---

## Overview

ClearDues is an Invoice Evidence & Acceptance Intelligence platform built for MSMEs and their finance teams. The visual language balances **editorial authority** on marketing and authentication surfaces—deep charcoal grounds, oversized geometric typography, and frosted glassmorphic dashboard previews—with **surgical clarity** inside the operational workspace, where a persistent dark navigation rail frames a bright, high-legibility light workspace.

The system is designed for financial trust: every number aligns cleanly in tabular figures, status signals are paired with explicit labels and icons, and mint-green accents highlight verified acceptance, completeness, and primary actions without visual noise.

## Colors

The palette pairs deep charcoal-emerald neutrals with a vibrant **Mint Green** (`#34D399` / `#5AF0B3`) accent.

- **Dark Surfaces (Marketing, Auth & App Rail):** Deep charcoal-tinted neutrals (`#0E1511` surface, `#161D19` low container, `#1A211D` card container) prevent pure-black halation while giving mint-green highlights and glassmorphic cards crisp separation.
- **Light Surfaces (Operational Workspace):** Clean, low-glare daylight neutrals (`#F4FBF4` background, `#FFFFFF` lowest card surface, `#EEF6EE` subtle containers) maximize legibility for dense invoice tables, ageing charts, and evidence checklists.
- **Semantic States:** Mint-emerald (`#10B981` / `#006C4B`) signals accepted invoices and verified evidence; warm amber (`#904C16` / `#FFA668`) signals pending buyer acceptance or missing documents; crimson (`#BA1A1A` / `#FFB4AB`) signals overdue exceptions and disputes.

```yaml
colors:
  accent: "#34D399"
  on-accent: "#003825"
  success: "#059669"
  on-success: "#1C1C1C"
  warning: "#D97706"
  on-warning: "#2A2A2A"
  light:
    primary: "#006C4B"
    on-primary: "#FFFFFF"
    primary-container: "#34D399"
    on-primary-container: "#003825"
    secondary: "#356851"
    on-secondary: "#FFFFFF"
    secondary-container: "#B8EFD1"
    on-secondary-container: "#1C503A"
    tertiary: "#904C16"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#FFDCC7"
    on-tertiary-container: "#502400"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#F4FBF4"
    on-background: "#161D19"
    surface: "#F4FBF4"
    surface-dim: "#D4DCD5"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#EEF6EE"
    surface-container: "#E8F0E9"
    surface-container-high: "#E2EAE3"
    surface-container-highest: "#DDE4DD"
    on-surface: "#161D19"
    surface-variant: "#D7E6DB"
    on-surface-variant: "#3C4A42"
    outline: "#6C7A71"
    outline-variant: "#BBCAC0"
    inverse-surface: "#2B322E"
    inverse-on-surface: "#EBF3EC"
    inverse-primary: "#45DFA4"
  dark:
    primary: "#5AF0B3"
    on-primary: "#003825"
    primary-container: "#34D399"
    on-primary-container: "#003825"
    secondary: "#9DD2B6"
    on-secondary: "#003825"
    secondary-container: "#1C503A"
    on-secondary-container: "#B8EFD1"
    tertiary: "#FFB787"
    on-tertiary: "#502400"
    tertiary-container: "#723600"
    on-tertiary-container: "#FFDCC7"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#0E1511"
    on-background: "#DDE4DD"
    surface: "#0E1511"
    surface-dim: "#09100C"
    surface-bright: "#333B36"
    surface-container-lowest: "#09100C"
    surface-container-low: "#161D19"
    surface-container: "#1A211D"
    surface-container-high: "#242C27"
    surface-container-highest: "#2F3632"
    on-surface: "#DDE4DD"
    surface-variant: "#3C4A42"
    on-surface-variant: "#BBCAC0"
    outline: "#85948B"
    outline-variant: "#3C4A42"
    inverse-surface: "#DDE4DD"
    inverse-on-surface: "#2B322E"
    inverse-primary: "#006C4B"
```

## Typography

ClearDues pairs **Afacad Flux** for bold, editorial geometric headlines with **Instrument Sans** for crisp UI copy and **Source Code Pro** for invoice IDs, PO numbers, and financial figures. All currency amounts, percentages, and table figures use `tabular-nums`.

```yaml
typography:
  display-xl:
    fontFamily: "Afacad Flux"
    fontSize: 56px
    fontWeight: 700
    lineHeight: 62px
    letterSpacing: -1.5px
  display-xl-mobile:
    fontFamily: "Afacad Flux"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.75px
  display-lg:
    fontFamily: "Afacad Flux"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 50px
    letterSpacing: -1px
  display-lg-mobile:
    fontFamily: "Afacad Flux"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Afacad Flux"
    fontSize: 34px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.5px
  headline-lg-mobile:
    fontFamily: "Afacad Flux"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Afacad Flux"
    fontSize: 26px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.25px
  headline-sm:
    fontFamily: "Afacad Flux"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Instrument Sans"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.1px
  title-md:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 17px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.25px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.4px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
```

## Layout & Spacing

Marketing and authentication pages use a centered `1280px` max-width container with generous vertical rhythm (`64px`–`96px` section breaks). The operational application uses a hybrid **Persistent Dark Rail + Fluid Light Workspace** shell: a fixed `256px` dark navigation sidebar on desktop (collapsible drawer on mobile) paired with a `12-column` fluid light workspace with `24px` gutters.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 64px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy relies on two complementary strategies:
- **Glassmorphism on Dark Surfaces:** Floating dashboard preview cards, hero overlays, and the login panel use translucent dark containers (`bg-dark-surface-container/80 backdrop-blur-xl`) with subtle `1px` `border-dark-outline-variant/40` borders.
- **Tonal Layering on Light Workspaces:** Operational cards sit on `bg-light-surface-container-lowest` (`#FFFFFF`) over `bg-light-background` (`#F4FBF4`) with crisp `1px` `border-light-outline-variant/60` hairlines and minimal ambient shadow.

## Shapes

Primary CTAs, navigation pills, and status badges use full pill radii (`9999px`) to echo the approachable fintech aesthetic, while dashboard cards, modals, and data tables use clean `16px` (`lg`) and `12px` (`md`) corners.

```yaml
rounded:
  sm: 6px
  DEFAULT: 10px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Motion is crisp, purposeful, and understated. Interactive controls respond within `120ms`, while floating cards and drawers enter with a smooth deceleration curve. Respect `prefers-reduced-motion` and animate only `transform`, `opacity`, and color properties.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 160ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Direct, financially literate, reassuring, and free of buzzwords. Speak to MSME founders, CFOs, and AR controllers in concrete operational terms.
- **Terminology:** Use consistent domain terms: *Invoice*, *Buyer*, *Evidence Pack* (PO, Invoice, Delivery Proof / POD, GRN), *Acceptance Status*, *Ageing*, and *Exception*.
- **Action Labels:** Use outcome-oriented verb phrases (`Upload GRN`, `Request Buyer Acceptance`, `Resolve Exception`, `Export Evidence Pack`).
- **Numbers & Demo Data:** Always format currency with `tabular-nums`, use realistic MSME invoice numbers (`INV-2026-4819`), buyer names (`Apex Precision Gears Pvt. Ltd.`, `Vanguard Retail Logistics`, `Kaveri Agro Exports`), and clearly label sample workspace data where appropriate.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
