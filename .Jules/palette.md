## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2024-05-18 - Dynamically injected HTML template string accessibility
**Learning:** UI components like HUDs and docks injected via template literals in `.ts` files bypass standard HTML linters. This leads to common accessibility omissions (like missing `aria-label`s on icon-only buttons) that are hard to catch through automated `.html` testing.
**Action:** Always manually audit and maintain HTML attributes directly within these TS templates for proper accessibility in dynamically generated views.
