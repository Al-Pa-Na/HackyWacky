import pathway as pw
from pw_engine.schemas import Appointment
from ai.routing import route_department
from ai.summary import doctor_summary

appointments = pw.io.jsonlines.read(
    "/mnt/d/HackyWacky/backend/data/appointments.jsonl",
    schema=Appointment,
    mode="streaming"
)

with_dept = appointments.with_columns(
    department=pw.apply(route_department, pw.this.symptoms)
)

with_summary = with_dept.with_columns(
    summary=pw.apply(doctor_summary, pw.this.symptoms, pw.this.department)
)

live_state = with_summary.select(
    pw.this.appointment_id,
    pw.this.uhid,
    pw.this.symptoms,
    pw.this.department,
    pw.this.status,
    pw.this.created_at
)

doctor_view = with_summary.select(
    pw.this.appointment_id,
    pw.this.uhid,
    pw.this.department,
    pw.this.summary
)

pw.io.jsonlines.write(
    live_state,
    "/mnt/d/HackyWacky/backend/data/live_state.jsonl"
)

pw.io.jsonlines.write(
    doctor_view,
    "/mnt/d/HackyWacky/backend/data/doctor_summary.jsonl"
)

pw.run()
