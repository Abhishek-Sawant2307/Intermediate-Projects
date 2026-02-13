"""A simple analog clock GUI built with Tkinter."""

from __future__ import annotations

import math
import time
import tkinter as tk
from dataclasses import dataclass


@dataclass(frozen=True)
class ClockStyle:
    """Configuration for clock look and feel."""

    size: int = 420
    background: str = "#f5f7fa"
    face_color: str = "#ffffff"
    border_color: str = "#2f3640"
    hour_hand: str = "#2f3640"
    minute_hand: str = "#487eb0"
    second_hand: str = "#e84118"


class AnalogClock:
    """Render and update an analog clock on a Tkinter Canvas."""

    def __init__(self, root: tk.Tk, style: ClockStyle | None = None) -> None:
        self.root = root
        self.style = style or ClockStyle()
        self.size = self.style.size
        self.center = self.size // 2
        self.radius = int(self.size * 0.42)

        self.root.title("Analog Clock")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=self.size,
            height=self.size,
            bg=self.style.background,
            highlightthickness=0,
        )
        self.canvas.pack(padx=14, pady=14)

        self._draw_face()
        self._update_time()

    def _draw_face(self) -> None:
        """Draw the outer face and hour marks."""
        cx, cy, r = self.center, self.center, self.radius

        self.canvas.create_oval(
            cx - r,
            cy - r,
            cx + r,
            cy + r,
            fill=self.style.face_color,
            outline=self.style.border_color,
            width=4,
        )

        for hour in range(1, 13):
            angle = math.radians(hour * 30 - 90)
            outer_x = cx + math.cos(angle) * (r - 8)
            outer_y = cy + math.sin(angle) * (r - 8)
            inner_x = cx + math.cos(angle) * (r - 30)
            inner_y = cy + math.sin(angle) * (r - 30)

            self.canvas.create_line(
                inner_x,
                inner_y,
                outer_x,
                outer_y,
                fill=self.style.border_color,
                width=3,
            )

            label_x = cx + math.cos(angle) * (r - 48)
            label_y = cy + math.sin(angle) * (r - 48)
            self.canvas.create_text(
                label_x,
                label_y,
                text=str(hour),
                fill=self.style.border_color,
                font=("Helvetica", 13, "bold"),
            )

        self.canvas.create_oval(
            cx - 7,
            cy - 7,
            cx + 7,
            cy + 7,
            fill=self.style.border_color,
            outline="",
        )

    def _hand_endpoint(self, angle_deg: float, length: float) -> tuple[float, float]:
        """Convert an angle and length to a canvas endpoint."""
        angle = math.radians(angle_deg - 90)
        x = self.center + math.cos(angle) * length
        y = self.center + math.sin(angle) * length
        return x, y

    def _update_time(self) -> None:
        """Update hand positions and schedule the next tick."""
        self.canvas.delete("hands")

        now = time.localtime()
        hour = now.tm_hour % 12
        minute = now.tm_min
        second = now.tm_sec

        hour_angle = (hour + minute / 60 + second / 3600) * 30
        minute_angle = (minute + second / 60) * 6
        second_angle = second * 6

        hour_end = self._hand_endpoint(hour_angle, self.radius * 0.52)
        minute_end = self._hand_endpoint(minute_angle, self.radius * 0.72)
        second_end = self._hand_endpoint(second_angle, self.radius * 0.82)

        self.canvas.create_line(
            self.center,
            self.center,
            *hour_end,
            fill=self.style.hour_hand,
            width=6,
            capstyle=tk.ROUND,
            tags="hands",
        )
        self.canvas.create_line(
            self.center,
            self.center,
            *minute_end,
            fill=self.style.minute_hand,
            width=4,
            capstyle=tk.ROUND,
            tags="hands",
        )
        self.canvas.create_line(
            self.center,
            self.center,
            *second_end,
            fill=self.style.second_hand,
            width=2,
            capstyle=tk.ROUND,
            tags="hands",
        )

        self.canvas.create_oval(
            self.center - 5,
            self.center - 5,
            self.center + 5,
            self.center + 5,
            fill=self.style.second_hand,
            outline="",
            tags="hands",
        )

        self.root.after(1000, self._update_time)


def main() -> None:
    root = tk.Tk()
    AnalogClock(root)
    root.mainloop()


if __name__ == "__main__":
    main()
