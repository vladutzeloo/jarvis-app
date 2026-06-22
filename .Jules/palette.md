## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-22 - Add ARIA Labels in Dynamic TypeScript HTML Templates
**Learning:** Discovered that UI components like docks and HUDs (e.g. in `src/world/*.ts`) are dynamically injected via template literals in TypeScript files. Because they bypass normal HTML linters, accessibility issues such as missing `aria-label` attributes on icon-only buttons can easily slip through.
**Action:** Conduct manual accessibility audits on any HTML injected via template literals in TypeScript files to ensure proper attributes like `aria-label` are present.
