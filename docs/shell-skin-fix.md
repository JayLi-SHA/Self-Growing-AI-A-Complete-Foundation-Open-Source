<!-- Stamp: JayLi·SHA1988 -->
# Shell skin checkup and fix (Him)

> Origin: the user found a square green box appearing after selecting the input, and pointed out "the shell already has its own box, no extra box is needed".
> This triggered a full GUI checkup — first find out what the shell already provides, then decide what to change.
> All measured via CDP (debug port 9222), not guessed. Only the display skin was changed; the body / bridge / three-layer boundary / features were untouched.

## 1. The green-box problem (fixed)

**Measured diagnosis** (CDP `CSS.getMatchedStylesForNode`): the green box came from a global fallback rule in
`primitives.css`:
```
button/a/input/textarea/select/[role...]:focus-visible
  → outline: 2px solid var(--ob-primary)  /* = #00C29A brand green */
```
`outline` does not follow border-radius → a square green box wrapped the rounded input slot, looking like an extra ring.
This is native OpenBuddy styling, not introduced by our attributed changes.

**Fix** (return-to-place principle: do not change the shell's keyboard accessibility, only remove controls that already have their own box from the unified green outline):
1. `apps/web/src/shared/ui/primitives.css`: removed `input/textarea/select` from the fallback selector
   — these controls already have their own border/input slot and express focus themselves; `button/a/role` keep the fallback for keyboard accessibility.
2. `apps/web/src/styles/app.css`: `textarea.wb-composer__input:focus/:focus-visible`
   explicitly sets `outline:none; box-shadow:none`, never drawing an extra box.

**Verification**: homepage textarea, skill search and library search inputs all show `outline:none` when focused;
keyboard Tab to a BUTTON still shows `outline:solid` (keyboard accessibility not harmed).

## 2. Full-interface checkup results

CDP walkthrough: homepage / Experts·Skills·Connectors / Automation / Library / Projects / Discover / More.

| Interface | Visible OpenBuddy strings | Input controls | Same green box |
|---|---|---|---|
| Homepage | 4 | 1 (textarea) | had → fixed |
| Experts·Skills·Connectors | 3 | 1 (search) | had → fixed |
| Automation | 3 | 0 | none |
| Library | 3 | 1 (search) | had → fixed |
| Projects | 3 | 1 (search) | none (already outline:none) |
| Discover / More | 3 each | 0 | none |

## 3. Brand return-to-place (fixed)

The user required "the shell is only a shell for accessing the body"; all user-visible brand strings were changed to "Him".
Only display text was changed, **not functional identifiers**: `id="openbuddy"`, package names `@openbuddy/*`,
environment variables, data-testid, i18n keys, protocol names and class names were all preserved.

| File | Change | Nature |
|---|---|---|
| `apps/web/index.html` | `<title>` → Him | display |
| `packages/services/src/apps/builtin.ts` | builtin app `name`→Him, `tagline`→local cognitive body (id unchanged) | display |
| `apps/web/src/features/home/HomePage.tsx` | `home__brand` → Him | display |
| `apps/web/src/features/sessions/Sidebar.tsx` | sidebar logo text → Him | display |
| `apps/web/src/app/shell/TitleBar.tsx` | menu/aria/title/span → Him | display + accessibility |
| `apps/web/src/features/settings/AboutDialog.tsx` | about title/alt/aria → Him | display + accessibility |
| `packages/services/src/apps/builtin.test.ts` | updated 2 assertions accordingly | test follow-up |

**Verification**: after GUI restart the only visible brand strings are "Him" / "Him · local cognitive body",
title=Him, no OpenBuddy residue; builtin tests 3/3 pass.

## 4. Reversible
Each changed file has a `.himbaksrc` backup (cp of original); delete the change and restore the backup to roll back.

## 5. Boundary
Only the display skin was touched. The tool execution gate, skills/experts/connectors/library, provider configuration,
body him_v10.py / bridge him_bridge.py were all left unchanged.
