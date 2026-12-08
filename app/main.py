from fastapi import FastAPI
from app.logger import get_logger
from app.routes import home, flights
from version import __version__

logger = get_logger()
logger.info("Uruchamianie FlightPriceTracker API")

app = FastAPI(
    title="FlightPriceTracker API",
    description="API for monitoring flight prices and tracking flight offers.",
    version=__version__,
)

app.include_router(home.router)
app.include_router(flights.router)