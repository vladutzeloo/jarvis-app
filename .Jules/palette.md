## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-04 - Manual ARIA Labels for Injected Templates
**Learning:** Dynamically injected UI components (like the docks in `src/world/*.ts`) bypass standard HTML linters. This means we can't rely on automatic checks to catch missing accessibility attributes like `aria-label` on icon-only buttons in these areas.
**Action:** When adding or modifying interactive UI elements inside TypeScript template literals, proactively ensure accessibility standards are met by manually auditing and adding attributes such as `aria-label`.
