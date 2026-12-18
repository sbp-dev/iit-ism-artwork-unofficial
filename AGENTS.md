# Working on the merch designs

## Create or customise a design

1. Use `merchandise/<product>/<design>/<colour_variant>/`. Reuse the existing product and design folders when they match the request. For a new design, use a plural product folder such as `caps/` and a descriptive lowercase, hyphenated design name. Name the colour variant `<base-colour>_<artwork-colours>`, as in `navyblue_white-gold`. Create the variant's `working/`, `export/`, and `README.md`.
2. Find the requested SVG in the [artwork gallery](artwork/README.md). Embed a copy in the variant artwork so the SVG opens on its own. Keep recolours, resized copies, and complete designs with their variant. Use `working/` for drafts, comparisons, and editable mockups.
3. Save the current editable SVG in `export/`. Name it for the surface, such as `front.svg` for a cap with artwork only on the front. Keep the artwork page transparent and in millimetres. If sizing is unspecified, use a reasonable provisional size, such as the reused SVG's dimensions, and record it as an assumption.
4. Render a matching transparent PNG from each export SVG at 300 DPI or higher. Save a product preview as `export/preview.png` that shows the base colour and artwork placement. Keep the product silhouette in the preview. Use the [jacket tools](merchandise/jackets/centenary-varsity/tools/README.md) for the existing black and navy varsity jackets. They write working files to ignored `tmp/`. For other products or variants, make a separate mockup. Add `export/vendor_specific/<vendor>/` when there are vendor-specific files or instructions.
5. In the variant README, link to the source SVG, editable panel, PNG, and preview. Record the palette, dimensions, and placement, plus the decoration method and vendor requirements if known. Verify that the PNG matches the SVG, the preview shows the requested layout, and the links resolve. Keep provisional exports labelled as such in the README.
6. After saving and verifying the main files, ask the requester whether they want to keep any intermediate files, such as drafts, comparison images, or earlier proofs, in the variant's `working/` directory. If they have already asked to keep specific files, save those without asking again.

## Photorealistic previews

- If image generation is available and a realistic preview would help, generate a blank product in the variant’s colours and requested views. Use any supplied reference for the product shape, materials, framing, and lighting.
- Place the existing export SVG artwork on the generated product so logos, lettering, proportions, and placement match the design. Check the rendered details, particularly small lettering and curved text. Keep the flat placement proof for checking layout and describe the photorealistic preview as illustrative.
- Save the result as `export/preview-photorealistic.png` and link to it from the variant README. Keep an editable mockup in `working/` when practical. Use the standard placement proof when image generation is unavailable. See the [navy jacket studio mockup](merchandise/jackets/centenary-varsity/navyblue_white-gold/README.md#studio-mockup) for an example.

## Worked example

For the navy cap in the [quick start](README.md), use `merchandise/caps/crest-and-wordmark/navyblue_white-gold/`. Copy the [crest and wordmark SVG](artwork/elements/front-chest.svg), colour the `institute-crest` element gold and `institute-name` white, and preserve their spacing and proportions. Use `#17233D` for the navy cap, `#C6A052` for gold, and `#FFFFFF` for white unless the requester specifies different colours. Centre the full crest-and-wordmark arrangement on the cap's front in the mockup.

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

- Keep reusable pieces and combinations as SVG and transparent PNG pairs in `artwork/elements/`. Use black for single-colour artwork and preserve meaningful source colours or contrast. Updates to shared artwork reach a variant when its editable master is deliberately revised.
- Save finalized community concept artwork and its matching transparent 300 DPI PNG in `artwork/concepts/`.
- When adding an SVG/PNG pair, add a row to the [elements gallery](artwork/elements/README.md) or the [concepts gallery](artwork/concepts/README.md) in the same change. Use a descriptive title, link to the SVG and its matching PNG, and follow the gallery’s existing table format. Use the same-stem PNG for the main preview. Alternate reference PNGs such as `*_approved.png` can be noted alongside the pair.
- When renaming, moving, or removing a pair, update the affected gallery rows and any links to the files. Preserve applicable credits and permission notes, and check that the gallery links resolve before finishing.
- Include `@iit_ism` by default unless a design specifies otherwise. Give the handle its own named SVG group so contributors can move, hide, or remove it independently.
- Use named SVG groups for the illustration, lettering, and banners. Keep banner shapes separate from their lettering. Use editable text where practical and keep custom outlined lettering in its own named group.
- Keep institute names, official crests, and official wordmarks in named SVG groups that can each be hidden or removed without editing the illustration.
- Check [institute-mark permissions](artwork/README.md#institute-marks) and applicable third-party terms. If a local design uses an existing institute mark with unconfirmed permissions, record that status in the variant README for anyone who later publishes, prints, or sells it. Keep public credits and permission notices alongside the affected files or in the design README. Keep historical notes and original local references in ignored `archive/`.
