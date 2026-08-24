import cv2
import pytesseract
from solver import solve, print_board


def clean_cell(cell_img):
    h, w = cell_img.shape

    crop_h, crop_w = int(h * 0.15), int(w * 0.15)
    cropped = cell_img[crop_h : h - crop_h, crop_w : w - crop_w]

    resized = cv2.resize(cropped, (0, 0), fx=3.0, fy=3.0, interpolation=cv2.INTER_CUBIC)

    _, tesseract_img = cv2.threshold(resized, 120, 255, cv2.THRESH_BINARY)

    tesseract_img = cv2.copyMakeBorder(
        tesseract_img, 30, 30, 30, 30, cv2.BORDER_CONSTANT, value=255
    )

    _, check_img = cv2.threshold(resized, 120, 255, cv2.THRESH_BINARY_INV)

    return tesseract_img, check_img


def extract_board(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    height, width = gray.shape
    cell_h, cell_w = height // 9, width // 9

    board = []

    for row in range(9):
        current_row = []
        for col in range(9):
            cell_img = gray[
                row * cell_h : (row + 1) * cell_h, col * cell_w : (col + 1) * cell_w
            ]
            tesseract_img, check_img = clean_cell(cell_img)

            if cv2.countNonZero(check_img) < 150:
                current_row.append(0)
                continue

            config = "--psm 10 -c tessedit_char_whitelist=123456789"
            text = pytesseract.image_to_string(tesseract_img, config=config).strip()

            if text.isdigit():
                current_row.append(int(text))
            else:
                current_row.append(0)

        board.append(current_row)

    return board


if __name__ == "__main__":
    image_file = "sudoku.png"
    print(f"Extracting board from '{image_file}'...\n")

    extracted_board = extract_board(image_file)

    print("--- Extracted Board ---")
    print_board(extracted_board)
    
    # INTERACTIVE CORRECTION FEATURE
    print("\n[Optional] Please correct any OCR mistakes.")
    print("Format: row col value (e.g., 0 1 9). Enter 'q' to finish and solve.")
    
    while True:
        user_input = input("Correction (or 'q' to solve): ").strip()
        if user_input.lower() == 'q':
            break
        try:
            r, c, v = map(int, user_input.split())
            extracted_board[r][c] = v
            print(f"Updated cell [{r}][{c}] to {v}")
        except Exception:
            print("Invalid input. Please use the format: row col value (e.g., 0 1 9)")

    print("\n--- Final Board to Solve ---")
    print_board(extracted_board)
    print("\nSolving...\n")

    if solve(extracted_board):
        print("--- Solved Board ---")
        print_board(extracted_board)
    else:
        print("Unsolvable.")