from fastapi import FastAPI
from pydantic import BaseModel
import swisseph as swe

app = FastAPI()

class BirthData(BaseModel):
    year: int
    month: int
    day: int
    hour: float
    lat: float
    lon: float

@app.post("/birth-chart")
def birth_chart(data: BirthData):
    swe.set_ephe_path("./ephe")

    jd = swe.julday(data.year, data.month, data.day, data.hour)

    planets = {
        "Sun": swe.SUN,
        "Moon": swe.MOON,
        "Mercury": swe.MERCURY,
        "Venus": swe.VENUS,
        "Mars": swe.MARS,
        "Jupiter": swe.JUPITER,
        "Saturn": swe.SATURN,
        "Uranus": swe.URANUS,
        "Neptune": swe.NEPTUNE,
        "Pluto": swe.PLUTO,
    }

    result = {}

    for name, planet in planets.items():
        pos, _ = swe.calc(jd, planet)
        result[name] = round(pos[0], 2)

    return result
