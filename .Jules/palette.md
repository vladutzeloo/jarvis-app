## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-22 - ARIA Labels in Dynamically Injected HUD Buttons
**Learning:** In `src/world/`, UI components (like HUDs and docks) are dynamically injected via template literals in TypeScript files rather than being statically defined in `index.html`. Because these bypass normal HTML linters, several icon-only buttons (like close, play/pause, next, ask, etc.) were missing `aria-label`s.
**Action:** Added `aria-label` attributes directly to the HTML template strings in these TypeScript files. Will remember to manually audit dynamically injected UI elements for accessibility, as they aren't caught by static HTML linters.
