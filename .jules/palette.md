## 2024-06-05 - Missing ARIA Labels in Dynamic Templates
**Learning:** UI components such as docks and HUDs dynamically injected via template literals in TypeScript files bypass normal HTML linters. This leads to icon-only buttons easily missing required accessibility attributes like `aria-label`.
**Action:** Always manually audit HTML attributes in TypeScript template literals for icon-only buttons when making UI changes or reviewing new dynamic UI components.
