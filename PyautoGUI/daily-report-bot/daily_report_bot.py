"""Create a dated daily report by copying live weather text from Chrome."""

from __future__ import annotations

import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import pyautogui
import pyperclip
from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter


WEATHER_URL = "https://wttr.in/New+York?format=3"
COMMENT = "A quick weather update for today's report."
OUTPUT_DIR = Path(__file__).resolve().parent


def copy_weather_from_chrome() -> str:
    """Open the weather page in Chrome and copy its visible text."""
    subprocess.run(["open", "-a", "Google Chrome", WEATHER_URL], check=True)
    time.sleep(8)

    for _ in range(5):
        pyperclip.copy("")
        pyautogui.hotkey("command", "a")
        pyautogui.hotkey("command", "c")
        time.sleep(1)

        page_text = pyperclip.paste()
        for line in page_text.splitlines():
            normalized_line = " ".join(line.split())
            if "New York:" in normalized_line:
                return normalized_line

        time.sleep(2)

    raise RuntimeError(
        "Could not copy the New York weather text from Chrome. "
        "Check your internet connection and try again."
    )


def create_workbook(report_time: datetime, weather: str) -> Path:
    """Write the report headers and its single data row to an Excel workbook."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Daily Report"

    headers = ("Date & Time", "Fetched Data", "Comment")
    values = (report_time.strftime("%Y-%m-%d %H:%M:%S"), weather, COMMENT)
    sheet.append(headers)
    sheet.append(values)

    for cell in sheet[1]:
        cell.font = Font(bold=True)

    for column, width in enumerate((23, 48, 43), start=1):
        sheet.column_dimensions[get_column_letter(column)].width = width

    report_path = OUTPUT_DIR / f"daily_report_{report_time:%Y-%m-%d}.xlsx"
    workbook.save(report_path)
    return report_path


def main() -> None:
    if sys.platform != "darwin":
        raise OSError("This script is intended to run on macOS.")

    pyautogui.FAILSAFE = True
    report_time = datetime.now()
    weather = copy_weather_from_chrome()
    report_path = create_workbook(report_time, weather)

    subprocess.run(["open", "-a", "Numbers", str(report_path)], check=True)
    time.sleep(8)

    screenshot_path = OUTPUT_DIR / f"daily_report_{report_time:%Y-%m-%d}.png"
    subprocess.run(["screencapture", "-x", str(screenshot_path)], check=True)

    print(f"Excel report saved to: {report_path}")
    print(f"Screenshot saved to: {screenshot_path}")
    print(f"Fetched data: {weather}")


if __name__ == "__main__":
    main()
