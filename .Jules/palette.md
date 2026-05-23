## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-23 - Template Literal HTML By-Passes Linters
**Learning:** UI components such as docks and HUDs (e.g., in `src/world/*.ts`) are dynamically injected via template literals in TypeScript files rather than being statically defined in `index.html`. Because these bypass normal HTML linters, HTML attributes like `aria-label` must be manually audited and maintained directly within these TS templates for proper accessibility.
**Action:** When working on UI components, manually check inside TS files that dynamically inject HTML via template literals to ensure accessibility features like `aria-label`s are not missed.
