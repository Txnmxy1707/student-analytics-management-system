import os

import customtkinter as ctk
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from PIL import Image

import database

FONT = "Segoe UI"

CARD = "#22262e"
BORDER = "#2e3440"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
SECONDARY = "#2b313c"
SECONDARY_HOVER = "#353d4a"
TEXT = "#e6e9ef"
MUTED = "#8b93a3"
CONSOLE = "#1a1e25"

CHARTS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "charts"
)

CHART_FILES = {
    "Subject Average": "subject_average.png",
    "Student Totals": "student_totals.png",
    "Attendance": "attendance_chart.png"
}

CHART_SIZE = (560, 320)

BACKGROUND = CARD
FOREGROUND = TEXT
GRID_COLOR = "#3a4150"

analyticsTextbox = None
chartSegmented = None
chartLabel = None
chartImage = None


# ==========================
# ANALYTICS PAGE
# ==========================

def showAnalytics(contentFrame):

    global analyticsTextbox
    global chartSegmented
    global chartLabel

    header = ctk.CTkFrame(
        contentFrame,
        fg_color="transparent"
    )

    header.pack(
        fill="x",
        padx=24,
        pady=(18, 10)
    )

    titleLabel = ctk.CTkLabel(
        header,
        text="Analytics",
        font=(FONT, 22, "bold"),
        text_color=TEXT,
        anchor="w"
    )

    titleLabel.pack(anchor="w")

    subtitleLabel = ctk.CTkLabel(
        header,
        text="Performance summaries generated from your records",
        font=(FONT, 12),
        text_color=MUTED,
        anchor="w"
    )

    subtitleLabel.pack(anchor="w")

    # ---------- report card ----------

    reportCard = ctk.CTkFrame(
        contentFrame,
        corner_radius=12,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD
    )

    reportCard.pack(
        fill="x",
        padx=24,
        pady=(0, 10)
    )

    buttonFrame = ctk.CTkFrame(
        reportCard,
        fg_color="transparent"
    )

    buttonFrame.pack(
        fill="x",
        padx=16,
        pady=(12, 0)
    )

    topScorerButton = ctk.CTkButton(
        buttonFrame,
        text="Top Scorer",
        width=140,
        height=34,
        corner_radius=8,
        font=(FONT, 12, "bold"),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=topScorer
    )

    topScorerButton.pack(side="left", padx=(0, 8))

    classAverageButton = ctk.CTkButton(
        buttonFrame,
        text="Class Average",
        width=140,
        height=34,
        corner_radius=8,
        font=(FONT, 12, "bold"),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=classAverage
    )

    classAverageButton.pack(side="left", padx=(0, 8))

    subjectAverageButton = ctk.CTkButton(
        buttonFrame,
        text="Subject Average",
        width=140,
        height=34,
        corner_radius=8,
        font=(FONT, 12, "bold"),
        fg_color=SECONDARY,
        hover_color=SECONDARY_HOVER,
        command=subjectAverage
    )

    subjectAverageButton.pack(side="left")

    analyticsTextbox = ctk.CTkTextbox(
        reportCard,
        height=46,
        corner_radius=8,
        border_width=0,
        fg_color=CONSOLE,
        text_color=TEXT,
        font=(FONT, 12)
    )

    analyticsTextbox.pack(
        fill="x",
        padx=16,
        pady=(8, 12)
    )

    # ---------- chart card ----------

    chartCard = ctk.CTkFrame(
        contentFrame,
        corner_radius=12,
        border_width=1,
        border_color=BORDER,
        fg_color=CARD
    )

    chartCard.pack(
        fill="both",
        expand=True,
        padx=24,
        pady=(0, 18)
    )

    chartHeader = ctk.CTkFrame(
        chartCard,
        fg_color="transparent"
    )

    chartHeader.pack(
        fill="x",
        padx=16,
        pady=(12, 4)
    )

    chartTitle = ctk.CTkLabel(
        chartHeader,
        text="VISUAL REPORTS",
        font=(FONT, 11, "bold"),
        text_color=MUTED,
        anchor="w"
    )

    chartTitle.pack(side="left")

    chartSegmented = ctk.CTkSegmentedButton(
        chartHeader,
        values=list(CHART_FILES.keys()),
        command=showChart,
        height=28,
        corner_radius=6,
        font=(FONT, 11),
        selected_color=ACCENT,
        selected_hover_color=ACCENT_HOVER,
        unselected_color=SECONDARY,
        unselected_hover_color=SECONDARY_HOVER,
        text_color=TEXT
    )

    chartSegmented.set("Subject Average")

    chartSegmented.pack(side="right")

    chartLabel = ctk.CTkLabel(
        chartCard,
        text=""
    )

    chartLabel.pack(
        expand=True,
        pady=(0, 10)
    )

    generateCharts()

    showChart("Subject Average")


# ==========================
# SHOW CHART
# ==========================

def showChart(chartName):

    global chartImage

    if chartLabel is None:

        return

    chartPath = os.path.join(
        CHARTS_DIR,
        CHART_FILES[chartName]
    )

    if not os.path.exists(chartPath):

        generateCharts()

    try:

        image = Image.open(chartPath)

    except OSError:

        chartLabel.configure(
            text="Chart not available",
            image=None,
            text_color=MUTED
        )

        return

    chartImage = ctk.CTkImage(
        light_image=image,
        dark_image=image,
        size=CHART_SIZE
    )

    chartLabel.configure(
        text="",
        image=chartImage
    )


# ==========================
# TOP SCORER
# ==========================

def topScorer():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marks"
    )

    records = cursor.fetchall()

    analyticsTextbox.delete(
        "1.0",
        "end"
    )

    if not records:

        analyticsTextbox.insert(
            "end",
            "No marks records found. Add marks first."
        )

        conn.close()

        return

    highestTotal = 0

    topRoll = 0

    for record in records:

        total = (
            record[1]
            + record[2]
            + record[3]
            + record[4]
        )

        if total > highestTotal:

            highestTotal = total

            topRoll = record[0]

    analyticsTextbox.insert(
        "end",
        f"Top Scorer Roll Number: {topRoll}     Total Marks: {highestTotal}"
    )

    conn.close()


# ==========================
# CLASS AVERAGE
# ==========================

def classAverage():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marks"
    )

    records = cursor.fetchall()

    totalMarks = 0

    studentCount = 0

    for student in records:

        studentTotal = (
            student[1]
            + student[2]
            + student[3]
            + student[4]
        )

        totalMarks += studentTotal

        studentCount += 1

    analyticsTextbox.delete(
        "1.0",
        "end"
    )

    if studentCount > 0:

        average = totalMarks / studentCount

        analyticsTextbox.insert(
            "end",
            f"Class Average: {average:.2f}     Students: {studentCount}"
        )

    else:

        analyticsTextbox.insert(
            "end",
            "No marks records found. Add marks first."
        )

    conn.close()


# ==========================
# SUBJECT AVERAGE
# ==========================

def subjectAverage():

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marks"
    )

    records = cursor.fetchall()

    pythonTotal = 0
    dbmsTotal = 0
    javaTotal = 0
    mathsTotal = 0

    count = len(records)

    for student in records:

        pythonTotal += student[1]
        dbmsTotal += student[2]
        javaTotal += student[3]
        mathsTotal += student[4]

    analyticsTextbox.delete(
        "1.0",
        "end"
    )

    if count > 0:

        analyticsTextbox.insert(
            "end",
            f"Python: {pythonTotal/count:.2f}     "
            f"DBMS: {dbmsTotal/count:.2f}     "
            f"Java: {javaTotal/count:.2f}     "
            f"Maths: {mathsTotal/count:.2f}"
        )

    else:

        analyticsTextbox.insert(
            "end",
            "No marks records found. Add marks first."
        )

    conn.close()


# ==========================
# CHART GENERATION
# ==========================

def generateCharts():

    os.makedirs(
        CHARTS_DIR,
        exist_ok=True
    )

    conn = database.getConnection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM marks"
    )

    marksRecords = cursor.fetchall()

    cursor.execute(
        "SELECT * FROM attendance"
    )

    attendanceRecords = cursor.fetchall()

    conn.close()

    subjectChart(marksRecords)

    studentTotalsChart(marksRecords)

    attendanceChart(attendanceRecords)


def darkFigure(title):

    fig, axis = plt.subplots(
        figsize=(7, 4)
    )

    fig.patch.set_facecolor(BACKGROUND)

    axis.set_facecolor(BACKGROUND)

    axis.set_title(
        title,
        fontsize=14,
        fontweight="bold",
        color=FOREGROUND
    )

    axis.tick_params(colors=FOREGROUND)

    for spine in axis.spines.values():

        spine.set_color(GRID_COLOR)

    return fig, axis


def emptyChart(axis, message):

    axis.axis("off")

    axis.text(
        0.5,
        0.5,
        message,
        ha="center",
        va="center",
        fontsize=16,
        color="#8a8a8a"
    )


def saveChart(fig, fileName):

    fig.tight_layout()

    fig.savefig(
        os.path.join(CHARTS_DIR, fileName),
        dpi=150,
        facecolor=BACKGROUND
    )

    plt.close(fig)


def subjectChart(records):

    fig, axis = darkFigure("Subject Averages")

    if records:

        subjects = ["Python", "DBMS", "Java", "Maths"]

        averages = [

            sum(record[index] for record in records) / len(records)

            for index in (1, 2, 3, 4)
        ]

        bars = axis.bar(
            subjects,
            averages,
            color=["#3b82f6", "#00b894", "#e17055", "#a29bfe"]
        )

        axis.set_ylabel(
            "Average Marks",
            color=FOREGROUND
        )

        axis.set_ylim(0, 100)

        axis.grid(
            axis="y",
            linestyle="--",
            alpha=0.3,
            color=GRID_COLOR
        )

        axis.set_axisbelow(True)

        for bar, value in zip(bars, averages):

            axis.text(
                bar.get_x() + bar.get_width() / 2,
                value + 2,
                f"{value:.1f}",
                ha="center",
                fontsize=9,
                color=FOREGROUND
            )

    else:

        emptyChart(axis, "No Marks Data Yet")

    saveChart(fig, "subject_average.png")


def studentTotalsChart(records):

    fig, axis = darkFigure("Student Total Marks")

    if records:

        rolls = [str(record[0]) for record in records]

        totals = [

            record[1] + record[2] + record[3] + record[4]

            for record in records
        ]

        axis.bar(
            rolls,
            totals,
            color=ACCENT
        )

        axis.set_xlabel(
            "Roll Number",
            color=FOREGROUND
        )

        axis.set_ylabel(
            "Total Marks",
            color=FOREGROUND
        )

        axis.set_ylim(0, 400)

        axis.grid(
            axis="y",
            linestyle="--",
            alpha=0.3,
            color=GRID_COLOR
        )

        axis.set_axisbelow(True)

        axis.tick_params(
            axis="x",
            labelrotation=45
        )

    else:

        emptyChart(axis, "No Marks Data Yet")

    saveChart(fig, "student_totals.png")


def attendanceChart(records):

    fig, axis = darkFigure("Attendance Summary")

    if records:

        presentCount = 0
        absentCount = 0

        for record in records:

            if str(record[2]).strip().lower().startswith("p"):

                presentCount += 1

            else:

                absentCount += 1

        bars = axis.bar(
            ["Present", "Absent"],
            [presentCount, absentCount],
            color=["#00b894", "#e17055"]
        )

        axis.set_ylabel(
            "Records",
            color=FOREGROUND
        )

        axis.grid(
            axis="y",
            linestyle="--",
            alpha=0.3,
            color=GRID_COLOR
        )

        axis.set_axisbelow(True)

        for bar, value in zip(bars, [presentCount, absentCount]):

            axis.text(
                bar.get_x() + bar.get_width() / 2,
                value + 0.2,
                str(value),
                ha="center",
                fontsize=10,
                color=FOREGROUND
            )

    else:

        emptyChart(axis, "No Attendance Data Yet")

    saveChart(fig, "attendance_chart.png")
