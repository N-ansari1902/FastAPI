# Day 9 : Improving our API

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from config.city_tier import tier_1_cities, tier_2_cities
from schema.prediction_response import PredictionResponse
from model.predict import predict_output, model, MODEL_VERSION


app = FastAPI()

# Human-Readable
@app.get('/')
def home():
    return {'message' : 'Insurance Premium Prediction API'}

# Machine-Readable (for AWS Services like Kubernetes, ElasticLoadBalancer, etc.)
@app.get('/health')
def health_check():
    return {
        'status' : 'OK',
        'version' : MODEL_VERSION,
        'model_loaded' : model is not None
    }

# creating a api-endpoint for prediction to run
@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    #create proper input format for prediction (to be sent to model.pkl file thats why used dataframe)
    user_input = {
        'bmi' : data.bmi,
        "age_group" : data.age_group,
        'lifestyle_risk' : data.lifestyle_risk,
        'city_tier' : data.city_tier,
        'income_lpa' : data.income_lpa,
        'occupation' : data.occupation
    }

    # calling the model with input dataframe and storing its [0]th index response in variable 'prediction'
    
    try:
        prediction = predict_output(user_input)

        # return the result
        return JSONResponse(status_code=200, content={'response' : prediction})

    except Exception as e:
        return JSONResponse(status_code=500, content=str((e)))