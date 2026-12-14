English · [Türkçe](README.tr.md)

# Sounding

https://sounding.saltshell.dev

![Sounding main screen with sample tanks](assets/screenshot-en.png)

A tool I made to do ROB and bunker calculations on board quickly and without
mistakes. You load your own tank calibration tables and enter ullage/sounding,
temperature and density; GOV, VCF (ASTM 54B), GSV and weight are calculated.

Where there is no internet, use the "Download the offline version" link on the
page to get a single-file version and open it on your computer. No installation
needed.

## What it does

- Reads tables from Excel, CSV, PDF or a photo of the table
- Recognizes shipyard calibration booklets (even keel, trim and heel correction tables) from scans
- Trim and list correction, linear interpolation between table values
- ROB breakdown by fuel type and grade
- Free space check before bunker, quantity received, BDN comparison
- Excel output keeps its formulas, so you can carry on in Excel without the program
- Several ships, saved reports, Turkish and English

Data is kept only in the browser you use and is never sent to a server.
When you change computers, load the file you saved with "Back up" on the new one.

## License

MIT, see LICENSE. The open source libraries used and their licenses are listed
in THIRD-PARTY-NOTICES.txt: SheetJS (xlsx-js-style), pdfmake, PDF.js,
Tesseract.js, and the Inter and Space Grotesk fonts.

Övünç Şakacı · https://saltshell.dev
