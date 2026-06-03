## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.
## $(date +%Y-%m-%d) - Adding ARIA labels to UI template strings
**Learning:** Found that UI elements dynamically injected via template strings in TypeScript (like in `src/world/*.ts`) bypass standard HTML linters. These icon-only buttons often lack essential `aria-label`s.
**Action:** Always manually audit UI elements defined within TS template literals for proper accessibility attributes like `aria-label`, especially for icon-only controls.
