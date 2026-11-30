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

marksRollEntry = None
pythonMarksEntry = None
dbmsMarksEntry = None
javaMarksEntry = None
mathsMarksEntry = None
marksStatusLabel = None
marksTextbox = None


# ==========================
# MARKS PAGE
# ==========================

def showMarks(contentFrame):

    global marksRollEntry
    global pythonMarksEntry
    global dbmsMarksEntry
    global javaMarksEntry
    global mathsMarksEntry
    global marksStatusLabel
    global marksTextbox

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
        text="Marks",
        font=(FONT, 22, "bold"),
        text_color=TEXT,
        anchor="w"
    )

    titleLabel.pack(anchor="w")

    subtitleLabel = ctk.CTkLabel(
        header,
        text="Record subject marks for each student",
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
        text="ADD MARKS",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    formTitle.pack(
        anchor="w",
        padx=20,
        pady=(14, 6)
    )

    marksRollEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Roll Number",
        width=290,
        height=34,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    marksRollEntry.pack(padx=20, pady=4)

    pythonMarksEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Python Marks",
        width=290,
        height=34,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    pythonMarksEntry.pack(padx=20, pady=4)

    dbmsMarksEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="DBMS Marks",
        width=290,
        height=34,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    dbmsMarksEntry.pack(padx=20, pady=4)

    javaMarksEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Java Marks",
        width=290,
        height=34,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    javaMarksEntry.pack(padx=20, pady=4)

    mathsMarksEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Maths Marks",
        width=290,
        height=34,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    mathsMarksEntry.pack(padx=20, pady=4)

    addMarksButton = ctk.CTkButton(
        formCard,
        text="Add Marks",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13, "bold"),
        fg_color=ACCENT,
        hover_color=ACCENT_HOVER,
        command=addMarks
    )

    addMarksButton.pack(padx=20, pady=(12, 5))

    viewMarksButton = ctk.CTkButton(
        formCard,
        text="View Marks",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=viewMarks
    )

    viewMarksButton.pack(padx=20, pady=5)

    marksStatusLabel = ctk.CTkLabel(
        formCard,
        text="",
        font=(FONT, 12),
        anchor="w"
    )

    marksStatusLabel.pack(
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
        text="MARKSHEET",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    recordsTitle.pack(
        anchor="w",
        padx=20,
        pady=(16, 6)
    )

    marksTextbox = ctk.CTkTextbox(
        recordsCard,
        corner_radius=8,
        border_width=0,
        fg_color=CONSOLE,
        text_color=TEXT,
        font=("Consolas", 12),
        wrap="word"
    )

    marksTextbox.pack(
        fill="both",
        expand=True,
        padx=16,
        pady=(0, 16)
    )


# ==========================
# ADD MARKS
# ==========================

def addMarks():

    roll = marksRollEntry.get()

    pythonMarks = pythonMarksEntry.get()

    dbmsMarks = dbmsMarksEntry.get()

    javaMarks = javaMarksEntry.get()

    mathsMarks = mathsMarksEntry.get()

    if (
        roll == ""
        or pythonMarks == ""
        or dbmsMarks == ""
        or javaMarks == ""
        or mathsMarks == ""
    ):

        marksStatusLabel.configure(
            text="Please fill all fields",
            text_color="#e17055"
        )

        return

    try:

        rollNumber = int(roll)
        pythonNumber = int(pythonMarks)
        dbmsNumber = int(dbmsMarks)
        javaNumber = int(javaMarks)
        mathsNumber = int(mathsMarks)

    except ValueError:

        marksStatusLabel.configure(
            text="Roll number and marks must be numbers",
            text_color="#e17055"
        )

        return

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO marks
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            rollNumber,
            pythonNumber,
            dbmsNumber,
            javaNumber,
            mathsNumber
        )
    )

    conn.commit()

    conn.close()

    marksStatusLabel.configure(
        text="Marks added successfully",
        text_color="#00b894"
    )

    marksRollEntry.delete(0, "end")

    pythonMarksEntry.delete(0, "end")

    dbmsMarksEntry.delete(0, "end")

    javaMarksEntry.delete(0, "end")

    mathsMarksEntry.delete(0, "end")


# ==========================
# VIEW MARKS
# ==========================

def viewMarks():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marks"
    )

    records = cursor.fetchall()

    marksTextbox.delete(
        "1.0",
        "end"
    )

    if not records:

        marksTextbox.insert(
            "end",
            "No marks records yet."
        )

    for record in records:

        marksTextbox.insert(
            "end",
            f"Roll: {record[0]} | "
            f"Python: {record[1]} | "
            f"DBMS: {record[2]} | "
            f"Java: {record[3]} | "
            f"Maths: {record[4]}\n"
        )

    conn.close()
