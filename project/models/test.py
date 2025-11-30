from alchemical.aio import Model
import sqlalchemy as sa
import sqlalchemy.orm as so

class TestTable(Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.Text)
    age: so.Mapped[str] = so.mapped_column(sa.Numeric)
    address: so.Mapped[str] = so.mapped_column(sa.Text)