import sqlite3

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

rollEntry = None
nameEntry = None
courseEntry = None
phoneEntry = None
statusLabel = None
textbox = None


# ==========================
# STUDENT PAGE
# ==========================

def showStudents(contentFrame):

    global rollEntry
    global nameEntry
    global courseEntry
    global phoneEntry
    global statusLabel
    global textbox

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
        text="Students",
        font=(FONT, 22, "bold"),
        text_color=TEXT,
        anchor="w"
    )

    titleLabel.pack(anchor="w")

    subtitleLabel = ctk.CTkLabel(
        header,
        text="Add, search and view student records",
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
        text="NEW STUDENT",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    formTitle.pack(
        anchor="w",
        padx=20,
        pady=(16, 8)
    )

    rollEntry = ctk.CTkEntry(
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

    rollEntry.pack(padx=20, pady=5)

    nameEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Student Name",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    nameEntry.pack(padx=20, pady=5)

    courseEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Course",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    courseEntry.pack(padx=20, pady=5)

    phoneEntry = ctk.CTkEntry(
        formCard,
        placeholder_text="Phone Number",
        width=290,
        height=36,
        corner_radius=8,
        border_width=1,
        border_color=INPUT_BORDER,
        fg_color=INPUT,
        font=(FONT, 13)
    )

    phoneEntry.pack(padx=20, pady=5)

    addButton = ctk.CTkButton(
        formCard,
        text="Add Student",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13, "bold"),
        fg_color=ACCENT,
        hover_color=ACCENT_HOVER,
        command=addStudent
    )

    addButton.pack(padx=20, pady=(14, 5))

    searchButton = ctk.CTkButton(
        formCard,
        text="Search Student",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=searchStudent
    )

    searchButton.pack(padx=20, pady=5)

    viewButton = ctk.CTkButton(
        formCard,
        text="View All Students",
        width=290,
        height=38,
        corner_radius=8,
        font=(FONT, 13),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=viewStudents
    )

    viewButton.pack(padx=20, pady=5)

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
        text="RECORDS",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    recordsTitle.pack(
        anchor="w",
        padx=20,
        pady=(16, 2)
    )

    statusLabel = ctk.CTkLabel(
        recordsCard,
        text="",
        font=(FONT, 12),
        anchor="w"
    )

    statusLabel.pack(anchor="w", padx=20)

    textbox = ctk.CTkTextbox(
        recordsCard,
        corner_radius=8,
        border_width=0,
        fg_color=CONSOLE,
        text_color=TEXT,
        font=("Consolas", 12),
        wrap="word"
    )

    textbox.pack(
        fill="both",
        expand=True,
        padx=16,
        pady=(6, 16)
    )


# ==========================
# ADD STUDENT
# ==========================

def addStudent():

    roll = rollEntry.get()

    name = nameEntry.get()

    course = courseEntry.get()

    phone = phoneEntry.get()

    if roll == "" or name == "" or course == "" or phone == "":

        statusLabel.configure(
            text="Please fill all fields",
            text_color="#e17055"
        )

        return

    try:

        rollNumber = int(roll)

    except ValueError:

        statusLabel.configure(
            text="Roll number must be a number",
            text_color="#e17055"
        )

        return

    conn = database.getConnection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO students
            VALUES (?, ?, ?, ?)
            """,
            (
                rollNumber,
                name,
                course,
                phone
            )
        )

        conn.commit()

        statusLabel.configure(
            text="Student added successfully",
            text_color="#00b894"
        )

        rollEntry.delete(0, "end")

        nameEntry.delete(0, "end")

        courseEntry.delete(0, "end")

        phoneEntry.delete(0, "end")

    except sqlite3.IntegrityError:

        statusLabel.configure(
            text="Roll number already exists",
            text_color="#e17055"
        )

    conn.close()


# ==========================
# VIEW STUDENTS
# ==========================

def viewStudents():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students"
    )

    students = cursor.fetchall()

    textbox.delete(
        "1.0",
        "end"
    )

    if not students:

        textbox.insert(
            "end",
            "No students yet. Add one using the form."
        )

    for student in students:

        textbox.insert(
            "end",
            f"Roll: {student[0]} | "
            f"Name: {student[1]} | "
            f"Course: {student[2]} | "
            f"Phone: {student[3]}\n"
        )

    conn.close()


# ==========================
# SEARCH STUDENT
# ==========================

def searchStudent():

    roll = rollEntry.get()

    if roll == "":

        statusLabel.configure(
            text="Enter a roll number to search",
            text_color="#e17055"
        )

        return

    try:

        rollNumber = int(roll)

    except ValueError:

        statusLabel.configure(
            text="Roll number must be a number",
            text_color="#e17055"
        )

        return

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM students
        WHERE roll = ?
        """,
        (rollNumber,)
    )

    student = cursor.fetchone()

    textbox.delete(
        "1.0",
        "end"
    )

    if student:

        textbox.insert(
            "end",
            f"Roll: {student[0]}\n"
            f"Name: {student[1]}\n"
            f"Course: {student[2]}\n"
            f"Phone: {student[3]}"
        )

        statusLabel.configure(
            text=f"Found student {student[1]}",
            text_color="#00b894"
        )

    else:

        textbox.insert(
            "end",
            "Student not found"
        )

        statusLabel.configure(
            text="Student not found",
            text_color="#e17055"
        )

    conn.close()
