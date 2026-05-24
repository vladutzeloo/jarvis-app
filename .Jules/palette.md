## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.

## 2026-05-10 - Add ARIA Labels to Dynamically Injected HUD Buttons
**Learning:** Found multiple icon-only buttons (like mute/unmute, close, play, next, search, ask) in dynamically injected HUDs (e.g., `src/world/audio-hud.ts`, `src/world/dj.ts`, `src/world/librarian.ts`, `src/world/vault.ts`) that lacked accessible names. Because these UI components are dynamically injected via template literals in TypeScript files, they bypass normal HTML linters.
**Action:** Added descriptive `aria-label` attributes to these dynamically injected buttons to ensure proper accessibility for screen reader users. Added a note to manually audit accessibility for dynamically injected UI elements in TypeScript template literals.
