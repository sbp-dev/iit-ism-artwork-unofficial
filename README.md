# IIT (ISM) Dhanbad artwork repository

This independent, noncommercial, community project serves as a repository of editable vector artwork and design concepts related to IIT (ISM) Dhanbad. These maybe used for designing merchandise (e.g. for fests, reunions, etc.), websites, brochures, etc. See [terms of use](#terms-of-use) before using the artworks.

## Design concept previews

| Navy varsity jacket | Off-white cap | Wine-red mug |
| --- | --- | --- |
| ![Front and back of the navy centenary varsity jacket](merchandise/jackets/centenary-varsity/navyblue_white-gold/export/preview-photorealistic.png) | ![Off-white cap with the centenary seal centred on the front](merchandise/caps/centenary-celebrations/off-white_crimson-navy-gold/export/preview-photorealistic.png) | ![Two views of the wine-red mug showing the crest and lettering wrapping around the body](merchandise/mugs/crest-and-varsity-wordmark/wine-red_ivory-gold/export/preview-photorealistic.png) |

## Quickest start - Using AI Agents!

1. Clone the repository and open its root folder in your AI agent, such as Codex or Claude.
2. Ask the agent to read [AGENTS.md](AGENTS.md), then describe the product, artwork, colours, and placement you want. Include dimensions or a decoration method if you already know them.

> Create a navy-blue cap design using the [crest and wordmark SVG](artwork/front-chest.svg). Centre the artwork on the front of the cap, with the crest in gold and the wordmark in white.

The agent should create `merchandise/caps/crest-and-wordmark/navyblue_white-gold/` with a short variant README, the mockup source in `working/`, and the editable front SVG, transparent PNG, and cap preview in `export/`. Any assumed artwork dimensions should be marked provisional.

## Quickstart

Open a jacket's front or back in Inkscape, or browse the [artwork gallery](artwork/README.md) for SVG pieces to mix and match.

| Jacket | Editable in Inkscape | Preview and specifications |
| --- | --- | --- |
| Navy body, white sleeves, white and gold artwork | [Front SVG](merchandise/jackets/centenary-varsity/navyblue_white-gold/export/front.svg) · [Back SVG](merchandise/jackets/centenary-varsity/navyblue_white-gold/export/back.svg) | [Studio mockup](merchandise/jackets/centenary-varsity/navyblue_white-gold/export/preview-photorealistic.png) · [Dimensions and print files](merchandise/jackets/centenary-varsity/navyblue_white-gold/README.md) |
| Black body, off-white sleeves, white and gold artwork | [Front SVG](merchandise/jackets/centenary-varsity/black_white-gold/export/front.svg) · [Back SVG](merchandise/jackets/centenary-varsity/black_white-gold/export/back.svg) | [Studio mockup](merchandise/jackets/centenary-varsity/black_white-gold/export/preview-photorealistic.png) · [Dimensions and print files](merchandise/jackets/centenary-varsity/black_white-gold/README.md) |

## Customize a merchandise design

1. Download the SVGs from your chosen colour variant's `export/` folder and open them in [Inkscape](https://inkscape.org/). Use **File → Save As** to put your draft in that variant's `working/` folder. The existing jacket backs use Georgia for live lettering. Check that Georgia is available before editing or exporting to preserve the lettering’s appearance.
2. Use **Object → Layers and Objects** to select pieces and **Object → Fill and Stroke** to change their colours. Check the artwork and page dimensions in millimetres.
3. When the layout is ready, save the editable panels in `export/`. From those SVGs, export transparent PNGs using **File → Export → Page** at **300 DPI or higher at the documented print size**. The [jacket tools](merchandise/jackets/centenary-varsity/tools/README.md) refresh the garment preview for the existing black and navy varsity jackets using their saved export SVGs. For a new colour variant or product, make your own preview.
4. Check artwork dimensions and placement against the garment. Put vendor-specific instructions, illustrations, and any special files under `export/vendor_specific/<vendor>/`. If the vendor requests outlined lettering, convert live text to paths in a separate vendor copy.

## Contribute a new design

Clone this repository and create a folder at `merchandise/<product>/<design>/<colour_variant>/`.

- `product` is the type of merchandise, such as `caps`, `t-shirts`, `mugs`, or `hoodies`.
- `design` identifies the design or theme, such as `mining-department`, `class-of-2006-reunion`, or `centenary-varsity`.
- `colour_variant` identifies a colour combination for that design. Use `<base-colour>_<artwork-colours>` where possible. For example, `navyblue_white-gold` means a navy blue base with white and gold artwork. Record details such as sleeve colour in the variant's README.

For example, a black reunion hoodie with white lettering could go in `merchandise/hoodies/class-of-2006-reunion/black_white/`. Start your drafts in `working/` and use the variant's README to record the palette, dimensions, placement, and decoration method.

Submitting original artwork or design files by pushing to this repository or opening a pull request means you agree to share them under the [project licence (CC BY 4.0)](LICENSE). Your submission is enough. If your work includes institute marks or other third-party material, credit the source and include the applicable terms or permissions in your submission. Keep any public-facing notices alongside the affected artwork or in its design README.

## Directory structure

```text
artwork/                                  Shared SVGs and browsing PNGs
merchandise/<product>/<design>/<colour_variant>/
├── README.md                             Palette, dimensions, placement, decoration
├── working/                              Drafts, recolours, and comparisons
└── export/                               Editable panel SVGs, print PNGs, garment preview
    └── vendor_specific/<vendor>/         Instructions and files for a specific printer
archive/                                  Local history and source references (Git-ignored)
```

- **Browse, reuse, contribute.** `artwork/` groups reusable pieces in one place so people can browse the PNGs and pick the SVGs they need. If a draft adds a reusable shape or arrangement, such as a redrawn crest, copy it here as an SVG with a matching PNG. Default to black on transparent for one-colour artwork and preserve meaningful source colours or contrast. Recolours, resized copies, and finished panels stay with their colour variant.
- **Keep experiments with the design.** Use `working/` to try layouts and colours. Record a smaller print size in the variant's README.
- **Keep the finished design easy to find.** Embed copies of the pieces you use so each panel SVG is self-contained. Treat the SVGs in `export/` as the editable masters and refresh the print PNGs and garment preview after changes.

## Terms of Use

See the [project licence](LICENSE) for the full terms.

- Institute marks, such as crests, logos, and wordmarks, fall outside the project’s CC BY 4.0 grant, including when they appear in a design, preview, or export. If you use or redistribute artwork containing these marks, check whether you need permission from IIT (ISM) Dhanbad or affiliate bodies and obtain it where required.
- You can use, adapt, and share artwork covered by CC BY 4.0 for commercial or noncommercial purposes without paying royalties under the licence. When sharing the artwork or an adaptation, give the credit supplied with the work, link to the source and licence, and indicate any changes. The [artwork gallery](artwork/README.md) identifies the covered files from the initial collection and explains [institute-mark permissions](artwork/README.md#institute-marks).
- You are responsible for checking that your exports meet the vendor’s requirements, including placement, dimensions, and resolution. To the extent permitted by applicable law, the contributors and maintainers disclaim liability for disputes involving institute marks and problems with manufactured merchandise.
- By submitting original artwork or design files to this repository through a direct push or a pull request, you agree to license your contribution to the public under CC BY 4.0 for the rights you hold or are authorised to grant. The submission itself serves as your agreement.
