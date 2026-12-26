# nmanalyst.github.io

The web page of NMAnalyst, published by GitHub Pages at https://nmanalyst.github.io/.

- `index.html`: the page: a header with the licence box, then two tabs, NMAnalyst 1.0 (the three
  packages, the source line, the licences, the third-party components) and Supporting Information (the
  README of the SI files and their two archives). Its five downloads are the files of the release
  1.0-release of https://github.com/nmanalyst/nmanalyst, and open once the licence box is ticked.
- `fill_downloads.py`: writes each file's size and sha256 into the page from the release's own files:
  `python3 -I fill_downloads.py index.html <folder holding the release's files>`.

NMAnalyst is free software under the GNU General Public License, version 3 only, with an added permission
(see the page's Licences section).
