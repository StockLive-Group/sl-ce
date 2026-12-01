# NextLot editor support

Content Elements render inside NextLot lot descriptions. The August 2026 staging tests informed the current markup and the host stylesheet. The production update is reported to preserve the tags and attributes below. Verify preservation through the deployed editor and catalogue import during the NextLot test phase.

| Tags or attributes | Use |
|--------------------|-----|
| `details`, `summary`, `details[name]`, `details[open]` | Native disclosure, exclusive groups and a default-open item |
| `class` on allowed wrappers | Preserve component and layout selectors |
| `id`, `aria-*`, `tabindex` | Anchors, accessible relationships and focus for controls that need it |
| `section`, `nav`, `figure`, `figcaption` | Semantic wrappers with their classes intact |
| `button[type="button"]` | Native button markup when there is an actual action. Use links for navigation. |
| `img` with `src`, `alt`, `width`, `height`, `loading` | Images with alternative text and reserved space |
| `iframe` with `src`, `title`, `width`, `height`, `loading`, `allow`, `referrerpolicy` | Named embeds from hosts NextLot permits |

Use HTML and CSS. The integration excludes scripts, inline event handlers and `javascript:` URLs. Radio and checkbox controls were stripped in staging and were outside the requested production update.

## Stylesheet and markup

Keep tokens on component roots as well as `:root` so embedded content can resolve them if the host isolates the root. Load `css/host.css` last through the source entry point, or use the [catalogue bundle](../../catalogue/stocklive-content-elements.css). Keep the font at `../fonts/plus-jakarta-sans.woff2` relative to the bundle URL.

The [tab partial](../../partials/tabs/default.html) uses native disclosure semantics. Give every item in a group the same `name`, give each group on the page a distinct name, and set `open` on its default item. CSS wraps the summaries above the full-width open panel. Selecting the open summary again closes it. Authors can use the [author guide](author-guide.md) for paste-ready examples.

In the integration pass, check the saved and published HTML through both authoring paths, confirm any iframe source allowlist, and verify that the host preserves the component styles and can load the font.
