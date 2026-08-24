# Sudoku Solver (with OCR)

A Python script that takes a picture of a Sudoku puzzle, extracts the digits using OpenCV and PyTesseract, and solves it using a backtracking algorithm.

I initially built just the solver part, but manually typing out a 9x9 grid every time got annoying. So, I added image processing to do the heavy lifting.

## The OCR Quirk (and the workaround)

Tesseract is great, but it occasionally struggles with thick grid lines or specific digits (like 8 and 9) depending on the font. Instead of hardcoding fixes for one specific image, I added a quick interactive prompt. 

When you run the script, it prints the board it extracted. If the OCR missed a number or misread it, you can quickly fix it in the terminal before the solver kicks in. This keeps the script flexible for any image you throw at it.

## Usage

```bash
python3 main.py
```
*(Note: If you want to test your own image, just update the `image_file` variable at the bottom of `main.py`)*

## How it works

*   `clean_cell`: Crops the cell borders (to get rid of grid lines), resizes it (3x), and applies thresholds so Tesseract can actually read it.
*   `extract_board`: Slices the main image into 81 individual squares and runs the OCR.
*   `find_empty` & `valid`: Helper functions that check the standard Sudoku rules.
*   `solve`: The core recursive backtracking algorithm that fills the board.

## Demo

**Input Image (`sudoku.png`):**

![Input Sudoku](sudoku.png)

**Terminal Output:**

```text
Extracting board from 'sudoku.png'...

--- Extracted Board ---
0 0 0  | 0 0 0  | 0 2 5
4 0 5  | 2 0 0  | 0 0 0
0 6 0  | 0 3 0  | 0 0 0
...

[Optional] Please correct any OCR mistakes.
Format: row col value (e.g., 0 1 9). Enter 'q' to finish and solve.
Correction (or 'q' to solve): 0 1 9
Updated cell [0][1] to 9
Correction (or 'q' to solve): q

--- Final Board to Solve ---
0 9 0  | 0 0 0  | 0 2 5
4 0 5  | 2 0 0  | 0 0 0
...

Solving...

--- Solved Board ---
8 9 3  | 1 7 4  | 6 2 5
4 1 5  | 2 8 9  | 3 7 6
7 6 2  | 5 3 6  | 8 1 4
...
```