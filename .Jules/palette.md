## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - Add ARIA Labels to Dynamically Injected UI Components
**Learning:** Found several UI components (docks and HUDs in `src/world/*`) that are dynamically injected using template literals in TypeScript files. Because they bypass traditional HTML validation or static linters, accessibility issues (like icon-only buttons missing `aria-label`s) can easily slip through.
**Action:** Manually audit and add `aria-label` attributes directly to the template strings in TS files for components that generate HTML dynamically.
