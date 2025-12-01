from alchemical.aio import Model
import sqlalchemy as sa
import sqlalchemy.orm as so
from datetime import datetime

class Blog(Model):
    __tablename__ = "blogs"
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.Text)
    short_desc: so.Mapped[str] = so.mapped_column(sa.String(100))
    description: so.Mapped[str] = so.mapped_column(sa.Text)
    author: so.Mapped[int] = so.mapped_column(
        sa.ForeignKey("users.id", ondelete="CASCADE")
    )
    created_ts: so.Mapped[datetime] = so.mapped_column(server_default=sa.func.now())
    modified_ts: so.Mapped[datetime] = so.mapped_column(
        server_default=sa.func.now(),
        server_onupdate=sa.func.now(),
    )