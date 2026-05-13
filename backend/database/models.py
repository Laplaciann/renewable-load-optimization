from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import DateTime

from datetime import datetime

from backend.database.db import Base


class SimulationRun(Base):

    __tablename__ = "simulation_runs"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    total_compute_energy = Column(Float)

    total_grid_import = Column(Float)

    final_battery_soc = Column(Float)

    average_price = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )
