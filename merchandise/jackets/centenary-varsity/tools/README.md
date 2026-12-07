# Build and preview the centenary varsity jacket

Run the commands from the project root with Python 3. Use `navy` or `black` for the existing colour variants. The scripts write working files under `tmp/centenary-varsity/`.

## Refresh the garment preview

```text
python merchandise/jackets/centenary-varsity/tools/build_jacket.py navy --preview
```

The script reads `export/front.svg` and `export/back.svg` and writes `tmp/centenary-varsity/navyblue_white-gold/preview.svg`. Open it in Inkscape and export the page at 96 DPI for a 1580 × 720 PNG. After review, save the editable mockup in `working/preview.svg` and the PNG in `export/preview.png`. The mockup expects the panel SVG pages to use millimetres and shows provisional placement.

## Prepare and assemble working artwork

```text
python merchandise/jackets/centenary-varsity/tools/build_jacket.py navy --assemble
```

The script reads the groups in the colour variant's `working/` folder and writes candidate panels to `tmp/centenary-varsity/navyblue_white-gold/assembled/`. Compare them with the editable export SVGs before adopting any changes.

To regenerate the jacket's white and gold artwork groups from the shared library first, pass the generated folder to the assembly command.

```text
python merchandise/jackets/centenary-varsity/tools/build_artwork_groups.py
python merchandise/jackets/centenary-varsity/tools/build_jacket.py navy --assemble --groups tmp/centenary-varsity/artwork_groups
```

Use `--check navy` or `--check black` with `build_artwork_groups.py` to compare generated groups with the saved copies. Differences can reflect intentional edits.
