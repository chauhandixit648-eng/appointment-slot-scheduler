from datetime import datetime, timedelta, date

class AppointmentScheduler:

    def __init__(self):
        self.appointments = []
        self.working_start = "09:00"
        self.working_end = "17:00"
        self.holidays = []

    def add_holiday(self, holiday):
        self.holidays.append(holiday)

    def show_message(self):
        print("Real Estate Appointment Slot Scheduler")
        print("1. Book Appointment")
        print("2. View Appointments")
        print("3. Exit")


scheduler = AppointmentScheduler()

scheduler.show_message()