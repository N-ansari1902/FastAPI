# DAY - 3 & 4 : Learned about HTTP Methods; Path Params; Query Params.

from fastapi import FastAPI, Path, HTTPException, Query
import json

app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)

    return data


@app.get("/")
def home():
    return {'message' : 'Patient Management System API'}

@app.get("/about")
def about():
    return {'message' : 'A fully functional API to manage your patient records'}

@app.get("/view")
def view():
    data = load_data()
    return data

# ---- IMPLEMENTING A PATH PARAMETER ----
# patient_id is a path parameter here as it is dynamic
@app.get("/patient/{patient_id}")
def view_patient(patient_id : str = Path(..., description='ID of the patient in DB', example='P001')):
    # load all the patients
    data = load_data()
    
    if patient_id in data:
        return data[patient_id]

    raise HTTPException(status_code=404, detail='Patient not found')

# ---- IMPLEMENTING A QUERY PARAMETER ----
# How to use this endpoint : go to - localhost:8000/sort?sort_by={height/weight/bmi}&order={optional : asc/desc ; default: asc} - ex : localhost:8000/sort?sort_by=height&order=desc
@app.get('/sort')
def sort_patients(sort_by : str = Query(..., description='Sort on the basis of height, weight, or bmi'), order: str = Query('asc', description='Sort in ascending or descending order')):
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field. Select from {valid_fields}')

    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail=f'Invalid order. Select between asc or desc')

    data = load_data()
    
    # creating a sort order and then sorting it using sort_by and order_by fields as taken above.

    sort_order = True if order=='desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get('sort_by', 0), reverse=sort_order)

    return sorted_data