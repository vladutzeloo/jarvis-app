## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - Accessibility for Dynamically Injected UI
**Learning:** UI components dynamically injected via template literals in TypeScript files (like the docs or HUDs in `src/world/*.ts`) bypass standard HTML linters. Thus, accessibility attributes like `aria-label` for icon-only buttons can easily slip through the cracks since they don't appear in static `index.html`.
**Action:** When adding or auditing UI components in this codebase, explicitly check the template literals in TypeScript files for accessibility best practices, particularly for buttons that use symbols/icons instead of text.
