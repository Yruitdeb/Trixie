# Design

Proposed architecture, not implemented. Based on T3 and browser markers in the course guide. All paths below are relative to `src/` unless specified.

## Sitemap and wireframes

- [Sitemap](diagrams/sitemap.mmd)
- [Desktop wireframe](diagrams/wireframe-desktop.svg), 1280×800 conceptual viewport
- [Mobile wireframe](diagrams/wireframe-mobile.svg), 375 px wide scrolling layout (812 px target viewport)

Wireframes show Home with shared header/footer; the same shell applies to the four other pages. Content hierarchy: heading, supporting text, simple sections/cards and normal links. No interactive terminal, blinking cursor or required animation.

## UML diagrams

- [Use cases (PlantUML)](diagrams/use-case.puml): visitor interactions and owner content maintenance, not an authentication model.
- [Components (Mermaid)](diagrams/components.mmd): pages, shared assets, preference store and external links. Browser-only behavior; static HTTPS server.

## Architecture and page structure

| Page | File | Required markers and content |
|---|---|---|
| Home | index.html | intro; name, short focus, optional portrait, Projects/Contact calls to action |
| Education | education.html | education, subjects; university, school, completed/current lists |
| Projects | projects.html | projects; status-labeled work and skills |
| About | about.html | activities, plans; club, hobbies, future goals |
| Contact | contact.html | contact, privacy; email, verified GitHub, disclosure |

Proposed source map:

```text
src/
  index.html
  education.html
  projects.html
  about.html
  contact.html
  assets/
    css/styles.css
    js/translations.js
    js/app.js
    images/profile.webp   # only if supplied and approved
```

Use static HTML with complete English baseline content, semantic header/nav/main/footer and one h1 per page. Reuse the same shell markup (small deliberate duplication for five files); share CSS and JS. Scripts deferred and loaded in dependency order; no bundler. `translations.js` exposes a locale dictionary with stable keys for text, metadata, labels and alt text. `app.js` handles localization, theme and storage. Keep code and assets local. Relative links such as `projects.html` work from GitHub preview subpaths and InfinityFree root. Host serves files only; no API/database/authentication. Only src contents go to htdocs.

## Navigation

All five links always visible, wrap on smaller screens; no hidden menu required. Use `aria-current="page"` on current link. Header includes EN/RU/KK buttons with required test IDs and a labeled theme toggle; use a skip link before nav. Footer has compact contact/privacy links. Home links to Projects and Contact. All pages reachable from every page in one nav action. On mobile use stacked name/controls/nav and one-column content; no fixed-width panels. Avoid sticky headers that consume phone viewport. External links open normally; if new tab needed use `rel="noopener noreferrer"` and disclose it.

## Language switching

1. Fresh visit defaults to English (`en`); valid saved selection is applied when storage works. Language codes exactly `en`, `ru`, `kk` (not `kz`).
2. Provide three actual buttons every page: `data-testid="lang-en"`, `data-testid="lang-ru"`, `data-testid="lang-kk"`. Expose selection with `aria-pressed`. Accessible names identify languages.
3. On selection, update current page text, `<html lang>`, `<title>`, description, alt text, button names and status labels from dictionary; retain page URL and focus. Use `textContent` and safe attribute assignment, not HTML injection.
4. Validate translation key parity and owner-review all three versions. Fallback missing key to EN without crashing; any missing translation is a defect before release. Technical names may remain unchanged. If JS disabled, baseline English and native links remain; hide or disable nonfunctional enhancement controls using progressive enhancement.
5. All files UTF-8 with charset and viewport meta. If future mobile menu is introduced its toggle must have `data-testid="menu"` and keyboard support.

## Storage

Use two localStorage keys: `portfolio.language` with enum en/ru/kk and `portfolio.theme` with enum dark/light. Default EN/dark. Validate reads, wrap storage access in try/catch; maintain current selection in memory when blocked. No personal data, tracking, cookies created by app or cross-origin requests. On navigation with blocked storage defaults may reset; disclose as graceful limitation. Browser storage persists until cleared; preference is per origin.

## Visual system

Terminal-inspired, professional and minimal: restrained cyan accent, charcoal/gray surfaces, thin borders, prompt-like section labels (decorative only). Use system sans for long text and monospace for headings/technical labels. No pure white backgrounds or green accents. Proposed CSS tokens (verify contrast in tests):

| Token | Dark | Gray light |
|---|---|---|
| Background | #101418 | #E1E4E7 |
| Surface | #1B2229 | #D3D9DE |
| Main text | #DCE3E9 | #182129 |
| Muted text | #AAB8C4 | #45535F |
| Accent / link / focus | #67D9ED | #005B70 |
| Border | #657783 | #63727C |

Max content width 1080 px, responsive padding 16–32 px, 1.5 line height, 44 px target controls where practical, clear underlines for text links and visible outline. Use grid/flex with min-width:0, wrapping and `overflow-wrap` for long strings; images max-width:100%. Desktop portrait beside intro; mobile portrait above or below introduction. Grayscale only; omit image entirely if not supplied. No animation by default. Use logical heading order and meaningful alternative text. Status labels use text, not color alone.

## Design decisions and trade-offs

| ID | Decision / alternative | Benefits | Trade-off / mitigation |
|---|---|---|---|
| D-01 | Static multi-page HTML/CSS/JS instead of SPA/framework/PHP | Fits InfinityFree, transparent source, natural URLs, no build or backend | Shared shell repeated; maintain consistency using checklist and shared assets. |
| D-02 | Central locale dictionary + static EN baseline instead of 15 separate localized pages | Simple language switching on same page, less duplication, one translation source | JS needed for full localization; EN remains usable without JS; test key parity and all locales. |
| D-03 | localStorage preferences instead of cookies/accounts | No backend or identity collection, persistent choice | Storage may be blocked, settings may reset between pages; catch errors and preserve current page behavior. |
| D-04 | Restrained terminal look instead of simulated CLI or animation-heavy portfolio | Recruiter readability, accessible normal links, lower complexity | Less theatrical; cyan typography and prompt-inspired labels retain identity. |
| D-05 | Self-hosted approved portrait/system fonts instead of remote assets | Faster, simpler privacy/licensing | Portrait unavailable now; omit gracefully, add only approved file. |
| D-06 | Email and verified GitHub instead of contact form | No server/input validation or stored submissions | Email exposed to spam, depends on mail client; display readable address and disclose external services. |

## Reused components

Course template is scaffold only; source/license to be confirmed. No third-party UI libraries, icons, web fonts or copied website code planned. Reuse project-authored header structure, CSS tokens, translation dictionary and JS across pages. Record any later dependency or asset in LICENSES.md. References are assignment guidance, not copied designs.

## Verification and approvals

Design is a proposal, not teacher-approved. Compare to FR/NFR/AC IDs in requirements.csv; check every required marker from guide. Checkpoints 01/02 remain pending until real feedback. Testing and implementation occur in later sessions; no results asserted here.

## Session 2 implementation note (2026-12-06)

The implementation prompt specifies root-level `style.css`, `script.js`, `translations.js` and `assets/`. These supersede the proposed nested CSS/JS paths; the five-page architecture, translation mechanism and requirements are unchanged. A local original favicon is included. The home page uses a static technical summary panel while the optional portrait is absent. Owner review and teacher approval remain unrecorded; formal testing is pending.
<!-- FINALIZATION_AMENDMENT -->

## Implemented architecture and release amendment (2026-12-06)

Actual shared assets are `src/style.css`, `src/script.js` and `src/translations.js`; the local favicon is `src/assets/favicon.svg` and home portrait is `src/assets/profile.jpg`. The website is published using GitHub Actions to GitHub Pages; the student reports this alternative is allowed. All five static HTML files and eight sections remain. The original wireframes and UML are planning artifacts; the portrait now appears above the terminal summary in the home panel. Current component diagram paths reflect deployment.
