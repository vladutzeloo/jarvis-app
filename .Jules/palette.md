## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-06-02 - ARIA Labels in TypeScript Template Strings
**Learning:** Found that UI components (like docks and HUDs) in this app are dynamically injected via template literals in TypeScript files (e.g., `src/world/*.ts`), bypassing normal HTML linters. This caused several icon-only buttons (like Close, Play, Search, Mute) to be missing `aria-label` attributes, which reduces accessibility for screen reader users.
**Action:** Always manually audit and maintain HTML attributes like `aria-label` directly within TS template literals for dynamically injected UI components, as automated tools might miss them.
