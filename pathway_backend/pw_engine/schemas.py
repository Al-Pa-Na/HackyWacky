import pathway as pw

class Appointment(pw.Schema):
    appointment_id: str
    uhid: str
    symptoms: str
    department: str | None
    status: str
    created_at: str
