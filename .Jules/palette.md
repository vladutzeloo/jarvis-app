## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-31 - ARIA Labels in Dynamic Template Literals
**Learning:** Discovered that UI components such as 'docks' and 'HUDs' (e.g., in `src/world/*.ts`) are dynamically injected via template literals in TypeScript files rather than being statically defined in `index.html`. These bypass normal HTML linters, leaving icon-only buttons and inputs without accessible names.
**Action:** Manually audited and added `aria-label` attributes to buttons and inputs within these TypeScript template strings to ensure accessibility for dynamically injected UI elements.