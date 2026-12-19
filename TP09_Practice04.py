
class Patient:

    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


class Doctor:

    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization


class Appointment:

    def __init__(self, patient, doctor, date, time):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def display(self):
        print("Patient:", self.patient.name)
        print("Patient ID:", self.patient.patient_id)

        print("Doctor ID:", self.doctor.doctor_id)
        print("Specialization:", self.doctor.specialization)

        print("Date:", self.date)
        print("Time:", self.time)


class Hospital:

    def __init__(self, name):
        self.name = name
        self.appointments = []

    def book_appointment(self, patient, doctor, date, time):

        appointment = Appointment(
            patient, doctor, date, time
        )

        self.appointments.append(appointment)

        print("Appointment booked successfully")

    def cancel_appointment(self, appointment):

        if appointment in self.appointments:
            self.appointments.remove(appointment)
            print("Appointment cancelled")

        else:
            print("Appointment not found")

    def display_appointments(self):

        print("Hospital:", self.name)

        for appointment in self.appointments:
            print("--------------------")
            appointment.display()


# Create objects
patient = Patient("P001", "Dara")

doctor = Doctor("D001", "Cardiology")

hospital = Hospital("City Hospital")

# Book appointment
hospital.book_appointment(
    patient,
    doctor,
    "2026-12-20",
    "09:00 AM"
)

# Display appointments
hospital.display_appointments()
