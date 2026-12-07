# Working on the merch designs

## Create or customise a design

1. Use `merchandise/<product>/<design>/<colour_variant>/`. Reuse the existing product and design folders when they match the request. For a new design, use a plural product folder such as `caps/` and a descriptive lowercase, hyphenated design name. Name the colour variant `<base-colour>_<artwork-colours>`, as in `navyblue_white-gold`. Create the variant's `working/`, `export/`, and `README.md`.
2. Find the requested SVG in the [artwork gallery](artwork/README.md). Embed a copy in the variant artwork so the SVG opens on its own. Keep recolours, resized copies, and complete designs with their variant. Use `working/` for drafts, comparisons, and editable mockups.
3. Save the current editable SVG in `export/`. Name it for the surface, such as `front.svg` for a cap with artwork only on the front. Keep the artwork page transparent and in millimetres. If sizing is unspecified, use a reasonable provisional size, such as the reused SVG's dimensions, and record it as an assumption.
4. Render a matching transparent PNG from each export SVG at 300 DPI or higher. Save a product preview as `export/preview.png` that shows the base colour and artwork placement. Keep the product silhouette in the preview. Use the [jacket tools](merchandise/jackets/centenary-varsity/tools/README.md) for the existing black and navy varsity jackets. They write working files to ignored `tmp/`. For other products or variants, make a separate mockup. Add `export/vendor_specific/<vendor>/` when there are vendor-specific files or instructions.
5. In the variant README, link to the source SVG, editable panel, PNG, and preview. Record the palette, dimensions, and placement, plus the decoration method and vendor requirements if known. Verify that the PNG matches the SVG, the preview shows the requested layout, and the links resolve. Keep provisional exports labelled as such in the README.

## Photorealistic previews

- If image generation is available and a realistic preview would help, generate a blank product in the variant’s colours and requested views. Use any supplied reference for the product shape, materials, framing, and lighting.
- Place the existing export SVG artwork on the generated product so logos, lettering, proportions, and placement match the design. Check the rendered details, particularly small lettering and curved text. Keep the flat placement proof for checking layout and describe the photorealistic preview as illustrative.
- Save the result as `export/preview-photorealistic.png` and link to it from the variant README. Keep an editable mockup in `working/` when practical. Use the standard placement proof when image generation is unavailable. See the [navy jacket studio mockup](merchandise/jackets/centenary-varsity/navyblue_white-gold/README.md#studio-mockup) for an example.

## Worked example

For the navy cap in the [quick start](README.md), use `merchandise/caps/crest-and-wordmark/navyblue_white-gold/`. Copy [artwork/front-chest.svg](artwork/front-chest.svg), colour the `institute-crest` element gold and `institute-name` white, and preserve their spacing and proportions. Use `#17233D` for the navy cap, `#C6A052` for gold, and `#FFFFFF` for white unless the requester specifies different colours. Centre the full crest-and-wordmark arrangement on the cap's front in the mockup.

```text
merchandise/caps/crest-and-wordmark/navyblue_white-gold/
├── README.md
├── working/
│   └── preview.svg
└── export/
    ├── front.svg
    ├── front.png
    └── preview.png
```

## Shared artwork and permissions

- Keep one SVG and a matching transparent PNG in `artwork/` for each reusable geometry or arrangement. Use black for single-colour artwork and preserve meaningful source colours or contrast. Updates to shared artwork reach a variant when its editable master is deliberately revised.
- Check [institute-mark permissions](artwork/README.md#institute-marks) and applicable third-party terms. If a local design uses an existing institute mark with unconfirmed permissions, record that status in the variant README for anyone who later publishes, prints, or sells it. Keep public credits and permission notices alongside the affected files or in the design README. Keep historical notes and original local references in ignored `archive/`.
