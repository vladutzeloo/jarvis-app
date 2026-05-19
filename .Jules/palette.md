## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-23 - Dynamic InnerHTML A11y
**Learning:** UI components built dynamically via template literals (like HUDs and docks in `src/world/*.ts`) bypass standard HTML accessibility linters. This means icon-only buttons created this way often lack accessible names, breaking keyboard and screen reader experiences.
**Action:** Always manually audit template literals for semantic HTML and ARIA attributes (e.g., `aria-label` on buttons) when working with dynamically injected UI.
