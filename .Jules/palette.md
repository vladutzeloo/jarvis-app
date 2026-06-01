## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-01 - Missing ARIA Labels in Dynamically Injected UI Templates
**Learning:** Found an accessibility issue pattern specific to this app's components: dynamically injected UI components (like HUDs and docks in `src/world/*.ts`) bypassed static HTML linting and had icon-only buttons (like mute toggle, close buttons, play/pause controls) missing `aria-label` attributes. This rendered them inaccessible to screen readers.
**Action:** Added `aria-label` directly within the TypeScript template literals for these components. In the future, actively audit dynamically injected HTML structures in TS files for standard accessibility requirements, as they won't be caught by regular HTML linters.
