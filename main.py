from fastapi import fastapi
import pandas as pd 

app = FastAPI()

patients = pd.read_csv (". . /data/patients.csv")
admissions = pd.read_csv (". . /data/ admissions.csv")
doctors = pd.read_csv (" . . /data/ doctors.csv")
billing = pd.read_csv (" . . /data/ billing.csv")

@app.get("/")
def home():
    return { "messege": "Hospital Analytics API running"}

    @app.get ("/kpi/alos")
    def average_length_of_stay():
        admissions ["admission_date"] = pd.to_datetime(admissions["admission"])
        admissions["discharge_date"] = pd.to_datetime (admissions["discharge_date"])
        alos = (admissions["discharge_date"] - admissions["admission_date"]).dt.days.mean()
        return {"Average_Length_of_Stay": round(alos, 2)}

        @app.get("/kpi/doctor-utilization")
        def doctor_utilization():
            doctors["utilization"] = (doctors["booked_hours"] / doctors["available_hours"]) * 100
            return doctors[["doctor_id","utilization"]].to_dict(orient="records")

            @app.get("/kpi/cost-per-patient")
            def cost_per_patient():
                return
                billing.to_dict(orient="records")