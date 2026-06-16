## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-16 - TS Template Literal Accessibility Blindspot
**Learning:** UI components built dynamically using TS template strings (like docks and HUDs in `src/world/*.ts`) bypass standard HTML linters. This resulted in several icon-only buttons (close buttons, play/pause controls, search icons) missing `aria-label`s because they were not caught by automated checks.
**Action:** Manually audit template literals in TS files for standard accessibility requirements, specifically looking for icon-only buttons that require `aria-label` attributes.
