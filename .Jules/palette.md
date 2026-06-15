## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.
## 2024-06-15 - UI Docks Accessibility
**Learning:** UI components like docks and HUDs are dynamically injected via template literals in TypeScript files (e.g. `src/world/dj.ts`). This structure bypasses standard HTML linters.
**Action:** Always manually audit elements like `button` and `input` generated in TypeScript template strings to ensure they have appropriate `aria-label` or `aria-labelledby` attributes for screen reader accessibility.
