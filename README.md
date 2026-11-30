# College Management System

A small desktop app for keeping student records, attendance and marks. Everything
is saved in a local SQLite file, so it runs offline and there is nothing to set up
before the first launch.

It is written in Python. CustomTkinter handles the interface and Matplotlib draws
the charts.

## What it does

- Students page: add a student, search by roll number, or list everyone.
- Attendance page: mark a student present or absent for a date, and view the
  full register.
- Marks page: enter Python, DBMS, Java and Maths marks for a roll number.
- Analytics page: shows the top scorer, the class average and subject averages.
  The page also draws three charts (subject averages, total marks per student and
  attendance) and you can switch between them with the buttons above the chart.

Charts are saved in the `charts` folder as PNG files every time you open the
Analytics page, in case you need them for a report.

## How to run it

Open a terminal in this folder and install the two packages once:

```
pip install -r requirements.txt
```

Then start the app:

```
python main.py
```

You need Python 3.9 or newer. The database file (`college.db`) is created on the
first run, so you don't have to import anything by hand.

## Using it

1. Go to Students and add someone. Roll number, name, course and phone are all
   required, and the same roll number cannot be added twice.
2. Go to Marks and enter the marks for that roll number.
3. Go to Attendance and enter the roll number, the date in `YYYY-MM-DD` format,
   and Present or Absent.
4. Open Analytics and click one of the three buttons. The chart below updates
   from whatever is in the database.

If a table is empty, the app shows a short message instead of crashing. It also
checks that roll numbers and marks are numbers before saving.

## Files

```
main.py         window and sidebar
database.py     database connection and tables
student.py      students page
attendance.py   attendance page
marks.py        marks page
analytics.py    reports and chart drawing
college.db      the database (yours, so back it up if you need it)
requirements.txt
assets/         logo and icons
charts/         generated chart images
screenshots/    screenshots of each page
```

## Notes

- To start from an empty database, close the app, delete `college.db` and run it
  again. The tables are recreated automatically.
- The screenshots were taken while the app was running, so they show whatever
  data was in the database at that time.
- Marks and attendance do not check whether the roll number exists in the
  students table, so add the student first if you want clean reports.
