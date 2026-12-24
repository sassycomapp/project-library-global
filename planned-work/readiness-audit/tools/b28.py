"""Removal R10, approved by David on 2026-12-24: the content panel design. Run once from tools/."""
import ed
p = ed.G + 'adr-global/adr-form-architecture-and-state.md'
s = open(p, encoding='utf-8').read()
i = s.index('### Form Architecture: Content Panel Pattern'); j = s.index('### State Management: globals.py Module')
E = [(p, s[i:j], "### Form Architecture: Theme Layouts\n\nEach page form sits on a layout form built on a theme layout, and navigation follows the navigation record named above.\n\n**Back-button behavior:** Handled by the Anvil Routing dependency for public pages. In the admin and customer portal the browser's back button is limited; this is acceptable for V1.\n\n")]
for o in ["- Alternative: passing data via `self.item` on content panel forms (more structured but verbose)\n",
          "| Passing data via open_form() arguments | Not available with content panel pattern |\n",
          "- ✅ Stable layout across navigation — sidebar and header persist\n",
          "- ⚠️ Content panel forms must be designed to work without guaranteed state (defensive loading)\n"]:
    E.append((p, o, ""))
for start in ['| Multiple open_form() calls |', '| NavigationDrawerLayoutTemplate |']:
    a = s.index(start); E.append((p, s[a:s.index('\n', a) + 1], ""))
ed.apply(E)
