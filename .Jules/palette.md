## 2026-05-09 - Add ARIA Labels to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like settings, research, voice, camera toggles) in the main toolbar that lacked accessible names. Because they rely entirely on emojis (⚙, 🔬, 🔊, 📹), screen reader users would only hear the emoji names (which may be inaccurate or unhelpful in this context).
**Action:** Added descriptive `aria-label` attributes to these buttons to provide clear context (e.g., 'Open settings', 'Toggle text to speech') without altering the visual design.
## 2024-05-26 - Missing ARIA Labels in Dynamically Injected UI
**Learning:** UI components like HUDs and docks in this app are often dynamically injected using template literals in TypeScript files (e.g., `src/world/*.ts`), meaning they are not caught by standard static HTML linters. This pattern often leads to missing `aria-label` attributes on icon-only buttons.
**Action:** When performing accessibility sweeps, manually audit TypeScript files containing template strings (like `innerHTML = ...`) for interactive elements that lack text labels, rather than relying solely on scanning `index.html`.
