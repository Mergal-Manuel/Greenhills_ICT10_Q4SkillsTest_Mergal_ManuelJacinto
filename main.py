from pyscript import display, document
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import matplotlib.pyplot as plt



class trackerDatas:
    def __init__(self):
        self.data = {
            "Monday": 0,
            "Tuesday": 0,
            "Wednesday": 0,
            "Thursday": 0,
            "Friday": 0
        }

    def add_data(self, days1, values):
        self.data[days1] = values

    def get_array(self):
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        return days, np.array([self.data[day] for day in days])


tracker = trackerDatas()


def addData(e):
    document.getElementById("output").innerHTML = ' '
    days1 = document.getElementById("day").value
    values = document.getElementById("absence").value

    if values == "":
        values = 0 #nakakatamad magifelse
 
        

    tracker.add_data(days1, int(values))

    display(f"{days1} set to {values}", target="output")


def generated(e):
    document.getElementById("output").innerHTML = ' '
    days, absences = tracker.get_array()

    plt.figure()
    plt.plot(days, absences)
    plt.ylabel("Number of Absences")
    plt.xlabel("Days of the Week")
    plt.title("Weekly Attendance")

    display(plt, target='output')