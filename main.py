import os

import customtkinter as ctk
from PIL import Image

import analytics
import attendance
import database
import marks
import student

database.createTables()

FONT = "Segoe UI"

BG = "#1b1e24"
PANEL = "#15171c"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
TEXT = "#e6e9ef"
MUTED = "#8b93a3"
SIDEBAR_HOVER = "#232833"

ctk.set_appearance_mode("dark")


app = ctk.CTk(
    fg_color=BG
)

app.title("College Management System")

app.geometry("1000x600")

app.minsize(900, 600)


# ==========================
# SIDEBAR FRAME
# ==========================

sidebarFrame = ctk.CTkFrame(
    app,
    width=210,
    corner_radius=0,
    fg_color=PANEL
)

sidebarFrame.pack(
    side="left",
    fill="y"
)

sidebarFrame.pack_propagate(False)


# ==========================
# CONTENT FRAME
# ==========================

contentFrame = ctk.CTkFrame(
    app,
    corner_radius=0,
    fg_color=BG
)

contentFrame.pack(
    side="right",
    fill="both",
    expand=True
)


# ==========================
# BRAND
# ==========================

brandFrame = ctk.CTkFrame(
    sidebarFrame,
    fg_color="transparent"
)

brandFrame.pack(
    fill="x",
    padx=16,
    pady=(22, 26)
)

logoPath = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "assets",
    "logo.png"
)

if os.path.exists(logoPath):

    logoImage = ctk.CTkImage(
        light_image=Image.open(logoPath),
        dark_image=Image.open(logoPath),
        size=(38, 38)
    )

    logoLabel = ctk.CTkLabel(
        brandFrame,
        image=logoImage,
        text=""
    )

    logoLabel.pack(side="left")

brandText = ctk.CTkFrame(
    brandFrame,
    fg_color="transparent"
)

brandText.pack(
    side="left",
    padx=(10, 0)
)

nameLabel = ctk.CTkLabel(
    brandText,
    text="COLLEGE MS",
    font=(FONT, 13, "bold"),
    text_color=TEXT,
    anchor="w"
)

nameLabel.pack(anchor="w")

smallLabel = ctk.CTkLabel(
    brandText,
    text="Management System",
    font=(FONT, 10),
    text_color=MUTED,
    anchor="w"
)

smallLabel.pack(anchor="w")


# ==========================
# NAVIGATION LABEL
# ==========================

navLabel = ctk.CTkLabel(
    sidebarFrame,
    text="NAVIGATION",
    font=(FONT, 10, "bold"),
    text_color=MUTED,
    anchor="w"
)

navLabel.pack(
    fill="x",
    padx=20,
    pady=(0, 6)
)


# ==========================
# PAGE HANDLING
# ==========================

def clearContent():

    for widget in contentFrame.winfo_children():

        widget.destroy()


def showPage(pageFunction, activeButton):

    clearContent()

    pageFunction(contentFrame)

    for navButton in navButtons.values():

        navButton.configure(
            fg_color="transparent",
            hover_color=SIDEBAR_HOVER,
            text_color=MUTED,
            font=(FONT, 13)
        )

    activeButton.configure(
        fg_color=ACCENT,
        hover_color=ACCENT_HOVER,
        text_color="#ffffff",
        font=(FONT, 13, "bold")
    )


# ==========================
# SIDEBAR BUTTONS
# ==========================

navItems = [

    ("Students", student.showStudents),

    ("Attendance", attendance.showAttendance),

    ("Marks", marks.showMarks),

    ("Analytics", analytics.showAnalytics)
]

navButtons = {}

for navText, navPage in navItems:

    navButton = ctk.CTkButton(
        sidebarFrame,
        text=navText,
        anchor="w",
        height=40,
        corner_radius=8,
        fg_color="transparent",
        hover_color=SIDEBAR_HOVER,
        text_color=MUTED,
        font=(FONT, 13)
    )

    navButton.configure(
        command=lambda page=navPage, button=navButton: showPage(page, button)
    )

    navButton.pack(
        fill="x",
        padx=14,
        pady=3
    )

    navButtons[navText] = navButton


# ==========================
# SIDEBAR FOOTER
# ==========================

footerLabel = ctk.CTkLabel(
    sidebarFrame,
    text="Local SQLite Database",
    font=(FONT, 10),
    text_color=MUTED
)

footerLabel.pack(
    side="bottom",
    pady=16
)


# ==========================
# START APP
# ==========================

showPage(student.showStudents, navButtons["Students"])


if __name__ == "__main__":

    app.mainloop()
