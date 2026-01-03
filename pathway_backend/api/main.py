import pathway as pw
from pw_engine.schemas import Appointment

appointments = pw.io.python.read(
    Appointment,
    name="appointment_stream"
)

live_state = appointments.select(
    pw.this.appointment_id,
    pw.this.uhid,
    pw.this.symptoms,
    pw.this.department,
    pw.this.status,
    pw.this.created_at
)

pw.io.python.write(
    live_state,
    name="live_patient_state"
)

pw.run()
