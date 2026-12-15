# The waitfor identity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="lockup-dark.svg">
    <img src="lockup.svg" width="300" alt="Wait for it! Binoculars looking up and to the right.">
  </picture>
</p>

The binoculars are watching for the last dependency. Both pupils follow the same
point, so keep the tilt, the ivory lenses and the space between the barrels intact.
Use `waitfor` in searchable text and keep **Wait for it!** on one line in the artwork.

## Choose a file

| Use | Light surface | Dark surface |
| --- | --- | --- |
| Mark | [mark.svg](mark.svg) | [mark-dark.svg](mark-dark.svg) |
| Stacked signature | [lockup.svg](lockup.svg) | [lockup-dark.svg](lockup-dark.svg) |
| Circular or square avatar | [avatar.png](avatar.png) · 1024 × 1024, solid ivory | Same file |
| Transparent raster signature | [lockup.png](lockup.png) · 2940 × 2000 | Use the dark SVG |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="mark-dark.svg">
    <img src="mark.svg" width="96" alt="waitfor mark">
  </picture>
  &nbsp;&nbsp;&nbsp;
  <img src="avatar.png" width="96" alt="Square waitfor avatar">
</p>

- **Size.** Use the signature at 300 CSS px wide, with a minimum of 180 px.
  Below that, use the mark. At 32 px the gaze is clear. Reserve 16–24 px for
  places where the silhouette is enough. Use the avatar at 32 px or larger.
- **Space.** Leave at least one pupil diameter around the artwork, about 14%
  of the mark width or 9% of the signature width. The avatar has its own crop
  allowance. Upload the square as supplied.
- **Contrast.** Use the dark variants on GitHub dark (`#0D1117`). The ivory edge
  follows the outside of the binoculars, leaving the lenses and pupils unchanged.

| Color | Role |
| --- | --- |
| Navy `#0E2146` | Caps, rims, bridge, pupils and light-surface lettering |
| Teal `#009FA5` | Barrels and glints |
| Ivory `#FCEFD8` | Lenses, avatar background, dark-surface edge and lettering |
| Deep teal `#007C82` | “for” on white (5.0:1 contrast) |
| Bright teal `#27C6C6` | “for” on GitHub dark (9.0:1 contrast) |

## README snippets

After the shared files land on `main`, paste the appropriate block into the
consumer README. These public URLs follow compatible updates. Preserve the
filenames when revising the artwork. To pin a version, replace `main` in **both**
URLs with the full SHA of a merged commit. No local image copies are needed.

### waitfor

Insert above the existing `# waitfor` heading, leaving a blank line before it.
Keep the heading, badges, introduction and installation section.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/lockup-dark.svg">
    <img src="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/lockup.svg" width="300" alt="Wait for it! Binoculars looking up and to the right.">
  </picture>
</p>
```

### CLI

Replace only the first heading. The adjacent project name labels the mark.

```html
<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/mark-dark.svg">
    <img src="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/mark.svg" width="40" alt="">
  </picture>
  waitfor CLI
</h1>
```

### contrib

Replace only the first heading.

```html
<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/mark-dark.svg">
    <img src="https://raw.githubusercontent.com/go-waitfor/.github/main/brand/mark.svg" width="40" alt="">
  </picture>
  Waitfor integrations
</h1>
```

## Edit and regenerate

[mark.svg](mark.svg) is the master for all binocular geometry.
[lettering.svg](lettering.svg) contains original, hand-drawn outlines made for
go-waitfor under this repository’s [MIT license](../LICENSE). No font files or
third-party type licenses are required.

Edit those two sources, keeping their group IDs. [export.py](export.py) controls
placement, the dark treatment and avatar framing. From the repository root,
with Python 3.9+ and Inkscape on your PATH (tested with Inkscape 1.4), run

```sh
python3 brand/export.py
```

This rebuilds the dark mark, both signatures and both PNGs. Each SVG contains
its own geometry. Review the generated files on white and GitHub dark at their
intended sizes, then commit them together with the sources.
