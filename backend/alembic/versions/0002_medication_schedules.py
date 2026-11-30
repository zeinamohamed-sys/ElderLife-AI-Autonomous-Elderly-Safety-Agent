"""Medication schedules and dose history."""
from alembic import op
import sqlalchemy as sa
revision="0002"; down_revision="0001"; branch_labels=None; depends_on=None

def upgrade():
 bind=op.get_bind(); insp=sa.inspect(bind)
 if not insp.has_table("medication_schedules"):
  op.create_table("medication_schedules",sa.Column("id",sa.Integer,primary_key=True),sa.Column("elderly_id",sa.Integer,sa.ForeignKey("elderly.id",ondelete="CASCADE"),nullable=False),sa.Column("name",sa.String(120),nullable=False),sa.Column("instructions",sa.String(300),nullable=False,server_default=""),sa.Column("time",sa.String(5),nullable=False),sa.Column("weekdays",sa.String,nullable=False,server_default="[]"),sa.Column("start_date",sa.String(10)),sa.Column("end_date",sa.String(10)),sa.Column("active",sa.Integer,nullable=False,server_default="1"))
  op.create_index("ix_medication_schedules_elderly_id","medication_schedules",["elderly_id"])
 if not insp.has_table("medication_dose_logs"):
  op.create_table("medication_dose_logs",sa.Column("id",sa.Integer,primary_key=True),sa.Column("schedule_id",sa.Integer,sa.ForeignKey("medication_schedules.id",ondelete="CASCADE"),nullable=False),sa.Column("elderly_id",sa.Integer,sa.ForeignKey("elderly.id",ondelete="CASCADE"),nullable=False),sa.Column("scheduled_at",sa.DateTime,nullable=False),sa.Column("status",sa.String(12),nullable=False,server_default="pending"),sa.Column("recorded_at",sa.DateTime),sa.Column("recorded_by",sa.String))
  for col in ("schedule_id","elderly_id","scheduled_at"): op.create_index(f"ix_medication_dose_logs_{col}","medication_dose_logs",[col])
def downgrade():
 op.drop_table("medication_dose_logs"); op.drop_table("medication_schedules")
