import csv

from pathlib import Path

import datetime

def top_days(n):
    """
    Returns the top days that vehicles were towed.

    Inputs:
        n (int): Number of days to return.

    Output:
        A list of tuples where the first item is a date and the second item
        the number of vehicles towed on that date.

        There should only be 'n' elements, ordered by vehicles towed on the day.

        For example:
            [
              ("06/15/2022", 82),
              ("05/01/2022", 51),
              ("05/11/2022", 39),
            ]
    """
    
    highest_days = {}

    BASE_DIR = Path(__file__).parent
    csv_path = BASE_DIR / "towing.csv"

    with csv_path.open() as f:
        reader = csv.reader(f)
        for row in reader:
            date = row[0]
            if date in highest_days:
                highest_days[date] += 1
            else:
                highest_days[date] = 1

    highest_days_list = []

    for date in highest_days:
        highest_days_list.append((date, highest_days[date]))
        
    highest_days_list.sort(key=lambda item: item[1], reverse=True)

    return highest_days_list[0:n]

def day_summary():
    """
    Return a list of all days in chronological order, along with the
     number of cars towed for each day.

    Output:
        A list of tuples where the first item is a date and the second item the
         number of vehicles towed on that date.

        For example:
            [
              ("07/01/2022", 5),
              ("07/02/2022", 30),
              ... # truncated
              ("09/29/2022", 76),
            ]
    """
    summary = {}

    BASE_DIR = Path(__file__).parent
    csv_path = BASE_DIR / "towing.csv"

    with csv_path.open() as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            date = row[0]
            if date in summary:
                summary[date] += 1
            else:
                summary[date] = 1

    summary_list = [ ]

    for date in summary:
        summary_list.append((date, summary[date]))

    summary_list.sort(key=lambda item: datetime.datetime.strptime(item[0], "%m/%d/%Y"))

    return summary_list
    