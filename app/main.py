from fastapi import FastAPI
from app.routes import home, flights
from version import __version__

app = FastAPI(
    title="FlightPriceTracker API",
    description="API for monitoring flight prices and tracking flight offers.",
    version=__version__,
)

app.include_router(home.router)
app.include_router(flights.router)