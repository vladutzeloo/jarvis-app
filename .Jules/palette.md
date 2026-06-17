## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-17 - ARIA Labels in Dynamically Injected UI
**Learning:** Found that UI components dynamically injected via template literals in TypeScript files (like docks and HUDs in `src/world/*.ts`) bypass standard static HTML linters. This means accessibility attributes, such as `aria-label` for icon-only buttons, are often missed and must be manually audited and maintained.
**Action:** Added `aria-label`s to dynamically injected icon-only buttons and inputs in world components (DJ, Librarian, Vault, Audio HUD) to ensure screen reader compatibility, and will proactively check TypeScript templates for a11y attributes in future UX passes.
