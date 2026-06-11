## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - Add ARIA Labels to Dynamic TS Templates
**Learning:** UI components such as docks and HUDs (like in the World tab) dynamically injected via TS template literals bypass normal HTML linters. As a result, icon-only buttons inside these components often lack `aria-label` attributes compared to static components defined in `index.html`.
**Action:** Added `aria-label` attributes to dynamic icon-only buttons to improve accessibility in dynamically injected UI elements.
