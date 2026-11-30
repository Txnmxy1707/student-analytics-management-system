import customtkinter as ctk

import database

FONT = "Segoe UI"

CARD = "#22262e"
BORDER = "#2e3440"
INPUT = "#1b1f26"
INPUT_BORDER = "#333a47"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
SECONDARY = "#2b313c"
SECONDARY_HOVER = "#353d4a"
TEXT = "#e6e9ef"
MUTED = "#8b93a3"
CONSOLE = "#1a1e25"

attendanceRollEntry = None
attendanceDateEntry = None
attendanceStatusEntry = None
attendanceStatusLabel = None
attendanceTextbox = None


# ==========================
# ATTENDANCE PAGE
# ==========================

def showAttendance(contentFrame):

    global attendanceRollEntry
    global attendanceDateEntry
    global attendanceStatusEntry
    global attendanceStatusLabel
    global attendanceTextbox

    header = ctk.CTkFrame(
        contentFrame,
        fg_color="transparent"
    )

    header.pack(
        fill="x",
        padx=24,
        pady=(18, 12)
    )

    titleLabel = ctk.CTkLabel(
        header,
        text="Attendance",
        font=(FONT, 22, "bold"),
        text_color=TEXT,
        anchor="w"
    )

    titleLabel.pack(anchor="w")

    subtitleLabel = ctk.CTkLabel(
        header,
        text="Mark daily attendance and review the register",
        font=(FONT, 12),
        text_color=MUTED,
        anchor="w"
    )

    subtitleLabel.pack(anchor="w")

    body = ctk.CTkFrame(
        contentFrame,
        fg_color="transparent"
    )

    body.pack(
        fill="both",
        expand=True,
        padx=24,
        pady=(0, 18)
    )

    # ---------- form card ----------

    formCard = ctk.CTkFrame(
        body,
        width=330,
        corner_radius=12,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD
    )

    formCard.pack(
        side="left",
        fill="y"
    )

    formCard.pack_propagate(False)

    formTitle = ctk.CTkLabel(
        formCard,
        text="MARK ATTENDANCE",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    formTitle.pack(
        anchor="w",
        padx=20,
        pady=(16, 8)
    )

    attendanceRollEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Roll Number",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    attendanceRollEntry.pack(padx=20, pady=5)

    attendanceDateEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Date (YYYY-MM-DD)",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    attendanceDateEntry.pack(padx=20, pady=5)

    attendanceStatusEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Present / Absent",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    attendanceStatusEntry.pack(padx=20, pady=5)

    markButton = ctk.CTkButton(
        formCard,
        text="Mark Attendance",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13, "bold"),
        fg_color=ACCENT,
        hover_color=ACCENT_HOVER,
        command=markAttendance
    )

    markButton.pack(padx=20, pady=(14, 5))

    viewButton = ctk.CTkButton(
        formCard,
        text="View Attendance",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=viewAttendance
    )

    viewButton.pack(padx=20, pady=5)

    attendanceStatusLabel = ctk.CTkLabel(
        formCard,
        text="",
        font=(FONT, 12),
        anchor="w"
    )

    attendanceStatusLabel.pack(
        anchor="w",
        padx=20,
        pady=(4, 0)
    )

    # ---------- records card ----------

    recordsCard = ctk.CTkFrame(
        body,
        corner_radius=12,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD
    )

    recordsCard.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(16, 0)
    )

    recordsTitle = ctk.CTkLabel(
        recordsCard,
        text="REGISTER",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    recordsTitle.pack(
        anchor="w",
        padx=20,
        pady=(16, 6)
    )

    attendanceTextbox = ctk.CTkTextbox(
        recordsCard,
        corner_radius=8,
        border_width=0,
        fg_color=CONSOLE,
        text_color=TEXT,
        font=("Consolas", 12),
        wrap="word"
    )

    attendanceTextbox.pack(
        fill="both",
        expand=True,
        padx=16,
        pady=(0, 16)
    )


# ==========================
# MARK ATTENDANCE
# ==========================

def markAttendance():

    roll = attendanceRollEntry.get()

    date = attendanceDateEntry.get()

    status = attendanceStatusEntry.get()

    if roll == "" or date == "" or status == "":

        attendanceStatusLabel.configure(
            text="Please fill all fields",
            text_color="#e17055"
        )

        return

    try:

        rollNumber = int(roll)

    except ValueError:

        attendanceStatusLabel.configure(
            text="Roll number must be a number",
            text_color="#e17055"
        )

        return

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO attendance
        VALUES (?, ?, ?)
        """,
        (
            rollNumber,
            date,
            status
        )
    )

    conn.commit()

    conn.close()

    attendanceStatusLabel.configure(
        text="Attendance marked successfully",
        text_color="#00b894"
    )

    attendanceRollEntry.delete(0, "end")

    attendanceDateEntry.delete(0, "end")

    attendanceStatusEntry.delete(0, "end")


# ==========================
# VIEW ATTENDANCE
# ==========================

def viewAttendance():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM attendance"
    )

    records = cursor.fetchall()

    attendanceTextbox.delete(
        "1.0",
        "end"
    )

    if not records:

        attendanceTextbox.insert(
            "end",
            "No attendance records yet."
        )

    for record in records:

        attendanceTextbox.insert(
            "end",
            f"Roll: {record[0]} | "
            f"Date: {record[1]} | "
            f"Status: {record[2]}\n"
        )

    conn.close()
