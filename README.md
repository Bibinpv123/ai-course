# AI Course Project

This is my practice project from learning to work with AI.
It has two small parts: a first "hello" program, and a helper
that turns shop receipts into a simple list of my spending.

## What's in this folder

| File | What it is |
|---|---|
| `receipts/` | A folder where I put my shop receipts (PDF files). |
| `make_receipts_csv.py` | A small program that reads the receipts and makes the list. |
| `receipts.csv` | The list itself: one line per receipt with the **date**, **shop** and **amount paid**. Opens in Excel, Numbers or Google Sheets. |
| `hello.py` | My very first program. It just prints "Hello, I am learning AI!" |
| `CLAUDE.md` | A note for Claude (the AI assistant), telling it how I like to work. |

## What the receipt helper does

Instead of typing every receipt into a spreadsheet by hand, the
helper does it for me:

1. It opens each receipt in the `receipts` folder.
2. It finds three things on each one: the shop name at the top,
   the date, and the final **TOTAL** (including tax).
3. It writes them all into `receipts.csv`, one row per receipt.

Example of what the list looks like:

| date | shop | amount |
|---|---|---|
| 2026-11-21 | FRESHCART SUPERMARKET | 1410.15 |
| 2026-11-22 | GREENLINE FUELS | 3471.00 |

## How to use it each month

1. Put the new receipt PDFs into the `receipts` folder.
2. Open the **Terminal** app and type:
   ```
   cd "/Users/bibinpv/Desktop/Claude AI/Project/ai-course/ai-project"
   python3 make_receipts_csv.py
   ```
3. Open `receipts.csv` to see the updated list.

The first time on a new computer, run `pip3 install pypdf` once
before step 2. It installs the tool that reads PDFs.

## Good to know

- **PDFs only.** Photos of receipts (.jpg, .png) are skipped, and the
  helper tells you which ones. Ask Claude to read those.
- **Check odd receipts.** If a shop's receipt looks very different,
  the helper may miss something. It will say "Check these by hand"
  when that happens.
- The receipts in this project are fictional samples, used for practice.
