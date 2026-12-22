English · [Türkçe](README.tr.md)

# Sounding

https://sounding.saltshell.dev

A browser tool I made to do ROB and bunker calculations on board quickly and
without mistakes. You load your own tank calibration tables and enter
ullage/sounding, temperature and density; GOV, VCF (ASTM 54B), GSV and weight
are calculated.

## How to use

1. **Load your tables.** On Tank tables, choose an Excel, CSV or PDF file or a photo of the table.
2. **Enter the measurements.** On Measurement, enter ullage or sounding, temperature and density for each tank, and the trim.
3. **Save and report.** Save the measurement as a report and export it to Excel or PDF.

## Main screen

ROB for each group with a breakdown by fuel type and grade, and GOV, VCF, GSV
and weight for every tank. Overflow tanks are shown separately.

![Sounding main screen with sample tanks](assets/en/main.png)

## Loading tank tables

Excel, CSV, PDF and photos are read, and so are scanned shipyard calibration
booklets with their trim and heel correction tables.

Use one PDF per tank. All pages of a PDF are merged into one table and the tank
takes the name of the file, so name the file after the tank, for example
`FO 3S.pdf`. If a PDF holds several tanks, split it first. Before a table is added you
see it with its checks and can correct the name, group and unit.

![Review screen for a sample PDF table](assets/en/import.png)

Values read from a scan can be wrong by one digit and still be in order. Rows
whose volume step does not fit the rows around them are marked in orange.
Compare them with the paper table.

A long scan takes a while to read. The bar shows the progress of the whole file
and Cancel stops it without adding anything.

![Progress bar while page 6 of 15 is read](assets/en/import-progress.png)

The same made-up 15-page scan of one tank, before this rule and now:

![Before: one tank split into several, named from page headers](assets/en/import-before.png)

![Now: one tank named from the file](assets/en/import-after.png)

## Bunker

Enter the Ordered Quantity and the program works out the free space to 85% and
90% and suggests a split between tanks. After bunkering it compares Ship's
Figure with the BDN.

![Free space check and suggested split for 150 MT](assets/en/bunker.png)

## Reports

Measurements are saved with date and type (Noon, Arrival, Departure, Before
bunker, After bunker). Each report shows consumption and MT/day since the
previous one.

![Two noon reports with consumption](assets/en/reports.png)

## Excel output

The Excel file keeps its formulas: Interpolation, VCF 54B and totals work in
Excel without the program. Below is the ROB sheet as LibreOffice calculates it.

![ROB sheet of the Excel output](assets/en/excel.png)

## On a phone

The page fits narrow screens, so it also works on a phone.

<img src="assets/en/phone.png" width="390" alt="Main screen on a phone">

## Data stays in your browser

Data is kept only in the browser you use and is never sent to a server. When you
change computers, load the file you saved with "Back up" on the new one.

## Offline version

Where there is no internet, use the "Download the offline version" link on the
Tank tables page to get a single-file version and open it on your computer. No
installation needed.

## License

MIT, see LICENSE. The open source libraries used and their licenses are listed
in THIRD-PARTY-NOTICES.txt: SheetJS (xlsx-js-style), pdfmake, PDF.js,
Tesseract.js, and the Inter and Space Grotesk fonts.

Övünç Şakacı · https://saltshell.dev
