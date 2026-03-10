# %%
from pydantic import BaseModel, Field

# %%
class StudentData(BaseModel):
    school: str
    sex: str
    age: int
    address: str
    famsize: str
    Pstatus: str
    Medu: int
    Fedu: int
    Mjob: str
    Fjob: str
    reason: str
    guardian: str
    traveltime: int
    studytime: int
    failures: int
    schoolsup: str
    famsup: str
    paid: str
    activities: str
    nursery: str
    higher: str
    internet: str
    romantic: str
    famrel: int
    freetime: int
    goout: int
    Dalc: int
    Walc: int
    health: int
    absences: int
    G1: int
    G2: int

class Config:
    json_schema_extra = {
        "example": {
            "school": "GP", "sex": "F", "age": 18, "address": "U", "famsize": "GT3", "Pstatus": "A", "Medu": 4, "Fedu": 4, "Mjob": "at_home", "Fjob": "teacher", "reason": "course", "guardian": "mother", "traveltime": 2, "studytime": 2, "failures": 0, "schoolsup": "yes", "famsup": "no", "paid": "no", "activities": "no", "nursery": "yes", "higher": "yes", "internet": "no", "romantic": "no", "famrel": 4, "freetime": 3, "goout": 4, "Dalc": 1, "Walc": 1, "health": 3, "absences": 6, "G1": 5, "G2": 6
        }
    }


