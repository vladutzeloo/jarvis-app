## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-12 - Add ARIA Labels to Dynamically Injected Docks and HUDs
**Learning:** Found that TS string literals containing HTML (used for docks and HUDs bypassing standard linters) are prone to missing accessibility features like `aria-label` on icon-only buttons. The linter wouldn't catch these missing attributes.
**Action:** Manually audited TS files injecting HTML via template literals (like `src/world/*.ts`) and added `aria-label` to ensure all interactive elements remain accessible.
