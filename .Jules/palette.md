## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - Add ARIA Labels to Dynamically Injected HUD/Dock Icon Buttons
**Learning:** Found multiple icon-only buttons inside dynamically injected UI components (e.g., docks, HUDs in `src/world/*.ts`) that lacked accessible names. Because these are injected via template literals in TypeScript files, they bypass normal HTML linters, making it easy to overlook accessibility requirements like `aria-label`.
**Action:** When working with dynamically injected HTML template literals, always manually audit and maintain `aria-label` and other accessibility attributes directly within the TypeScript files, as automated linters will not catch these issues.
