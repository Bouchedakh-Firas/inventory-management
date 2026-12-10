---
name: vue-saas-redesign
description: Redesign this Vue 3 app's UI into a modern SaaS-style interface with a vertical left sidebar replacing the top navigation bar, a consistent spacing scale, and a polished, professional look. Use whenever the user asks to restyle, modernize, or re-layout the frontend, move navigation to a sidebar, make the app look more like a SaaS product or dashboard, tidy spacing or visual consistency, or polish the UI, even if they don't say "redesign". Covers client/src/App.vue, the views in client/src/views, and shared components.
compatibility: Vue 3 + Vite client in client/. No new dependencies. Verify with `npm run build` from client/ (Node 20.19+ or 22.12+).
---

# Vue SaaS Redesign

Turn the current top-bar layout into a sidebar-based SaaS interface without changing behavior. The app's routes, data flow, i18n keys, and API calls stay exactly as they are. Only the structure and presentation change.

## Read these first

Before editing, read:
- `client/src/App.vue`: the header (`.top-nav`, `.nav-container`, `.logo`, `.nav-tabs`), the `<router-view>` wrapper (`.main-content`), and the **unscoped** global styles at the bottom. Every view shares those global classes (`.card`, `.page-header`, `.stat-card`, `table`), so changing them changes every page.
- `client/src/components/FilterBar.vue`, `ProfileMenu.vue`, `LanguageSwitcher.vue`: these currently sit in the header or directly under it. They must be placed in the new layout.
- `client/CLAUDE.md`: the design system (slate palette: `#0f172a`, `#64748b`, `#e2e8f0`; status colors green/blue/yellow/red; no emojis in the UI).

## Target layout

- **Sidebar**: fixed to the left, about 240px wide, full viewport height, white background with a right border. It contains the logo and product name at the top, the six nav links (Overview, Inventory, Orders, Finance, Demand Forecast, Reports, plus Restocking if present) in the middle, and the language switcher and profile menu at the bottom.
- **Active link**: a left accent bar plus a tinted background, not a bottom underline. Keep the `router-link` active pattern (`$route.path === ...`) that App.vue already uses.
- **Content area**: `margin-left` equal to the sidebar width. Max width and padding come from the spacing scale. The FilterBar sits at the top of the content area, not across the full window.
- **Narrow screens** (under about 900px): collapse the sidebar off-screen and show a compact top bar with a menu button that toggles it. Do not leave a broken fixed sidebar over the content.
- Keep `z-index` sensible: the sidebar must stay below modals, and modals (TasksModal, ProfileDetailsModal, detail modals) must still overlay everything.

## Design tokens and spacing

Define tokens once at the top of the global styles in App.vue, as CSS custom properties on `:root`:

- Spacing scale on a 4px base: `--space-1` 4px, `--space-2` 8px, `--space-3` 12px, `--space-4` 16px, `--space-6` 24px, `--space-8` 32px. Use only these values for padding, margin, and gap. Stray values like 18px or 22px are what make a UI look inconsistent.
- Radius: one value for cards, one for controls (for example 8px and 6px).
- Colors: slate neutrals for text and borders, one accent blue (`#2563eb`) for active and primary actions, and the status colors only where they carry meaning.
- Shadows: one subtle elevation for cards and one for hover. Avoid heavy shadows.
- Type scale: a page title, a card title, body text, and a small caps label for stat labels. Keep the letter-spacing and weights consistent across views.

Then replace the hard-coded values in the global styles with those tokens. Do not rewrite every view's local `<style scoped>` block in one pass. Change the shared classes first, check the result, and only then touch view-specific styles that are clearly off-scale.

## Polish checklist

- Hover and focus states on every link, button, and table row. Use a visible focus ring (`outline` or `box-shadow`) for keyboard users.
- Page headers: consistent title size, subtitle color, and bottom margin on every view.
- Cards and stat cards: same padding, radius, and border on every page.
- Tables: consistent header background, row height, and divider lines. Keep `overflow-x: auto` on wrappers.
- Buttons: one primary style (blue fill) and one secondary style (white with border). Disabled state must look disabled.
- No emojis in the UI. Use text labels, or inline SVG icons if an icon is needed.

## Constraints (do not break these)

- Routes, `api.js`, the composables (`useFilters`, `useAuth`, `useI18n`), and the locale keys must not change.
- Do not change the data shown or the logic in the views. Layout and style only.
- Every visible string must still go through the existing i18n where it already does. Hard-coded English labels stay as they are unless you are asked to translate them.
- The `ProfileMenu` and `LanguageSwitcher` dropdowns must still open and close, and they must not be clipped by the sidebar's `overflow`. Check this explicitly.
- `FilterBar` must still work on every page that uses it.
- If you change a `.vue` file significantly, `client/CLAUDE.md` requires delegating that work to the `vue-expert` subagent. Do the planning and token work yourself, then hand the component edits to vue-expert with a concrete spec.

## Verification

1. From `client/`, run `npm run build`. It must succeed with no errors.
2. Check each route (`/`, `/inventory`, `/orders`, `/spending`, `/demand`, `/reports`, `/restocking`) returns 200 on the dev server, and that the built CSS contains the new tokens.
3. If a browser is available, check at widths of about 1440px and 800px: sidebar visible or collapsed correctly, no horizontal page scroll, active link highlighted, dropdowns and modals open above the sidebar.
4. Report plainly what you could not verify in a browser. If no browser is available, say so and do not claim the layout was visually checked.

## Output

When finished, report: the files changed, the tokens added, which views were restyled, the build result, and anything left unverified visually.
