from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def generate_chessboard_pdf(
    columns: int = 10,
    rows: int = 7,
    square_size_mm: float = 25.0,
    output_file: str = "shoe_calibration_chessboard.pdf",
) -> None:
    """
    Generate an A4-landscape printable chessboard calibration target.

    A board with 10 x 7 squares contains 9 x 6 inner corners.
    """

    # A4 landscape dimensions in millimetres
    page_width_mm = 297.0
    page_height_mm = 210.0

    board_width_mm = columns * square_size_mm
    board_height_mm = rows * square_size_mm

    if board_width_mm > page_width_mm or board_height_mm > page_height_mm:
        raise ValueError(
            f"The board is {board_width_mm} x {board_height_mm} mm "
            "and does not fit on A4 landscape."
        )

    # Create alternating black-and-white squares
    chessboard = np.fromfunction(
        lambda row, column: (row + column) % 2,
        (rows, columns),
        dtype=int,
    )

    # Convert millimetres to inches for Matplotlib
    mm_to_inches = 1 / 25.4

    fig = plt.figure(
        figsize=(
            page_width_mm * mm_to_inches,
            page_height_mm * mm_to_inches,
        )
    )

    # Centre the board on the A4 page
    left_margin_mm = (page_width_mm - board_width_mm) / 2
    bottom_margin_mm = (page_height_mm - board_height_mm) / 2

    axis = fig.add_axes(
        [
            left_margin_mm / page_width_mm,
            bottom_margin_mm / page_height_mm,
            board_width_mm / page_width_mm,
            board_height_mm / page_height_mm,
        ]
    )

    axis.imshow(
        chessboard,
        cmap="gray",
        interpolation="nearest",
        extent=[0, board_width_mm, board_height_mm, 0],
    )

    axis.set_xlim(0, board_width_mm)
    axis.set_ylim(board_height_mm, 0)
    axis.axis("off")

    output_path = Path(output_file)
    fig.savefig(
        output_path,
        format="pdf",
        dpi=300,
        bbox_inches=None,
        pad_inches=0,
    )

    plt.close(fig)

    print(f"Chessboard saved as: {output_path.resolve()}")
    print(f"Squares: {columns} columns × {rows} rows")
    print(f"Inner corners: {columns - 1} × {rows - 1}")
    print(f"Square size: {square_size_mm} mm × {square_size_mm} mm")
    print(f"Board size: {board_width_mm} mm × {board_height_mm} mm")


if __name__ == "__main__":
    generate_chessboard_pdf()