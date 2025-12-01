import sqlalchemy as sa
import sqlalchemy.orm as so
from alchemical import Model
from datetime import datetime

class User(Model):
    __tablename__ = "users"
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.Text)
    email: so.Mapped[str] = so.mapped_column(sa.Text)
    password: so.Mapped[str] = so.mapped_column(sa.Text)
    joined_ts: so.Mapped[datetime] = so.mapped_column(server_default=sa.func.now())
