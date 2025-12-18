from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum

from app.model import predict_revenue, model
from app.schemas import ShoppingData, Prediction

app = FastAPI()


# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Use your domain in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files BEFORE using templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="app/templates")



# Form UI route
@app.get("/", response_class=HTMLResponse)
def form_page(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

# Handle form submission
@app.post("/predict_form", response_class=HTMLResponse)
def predict_form(
    request: Request,
    Administrative: float = Form(...),
    Administrative_Duration: float = Form(...),
    Informational: float = Form(...),
    Informational_Duration: float = Form(...),
    ProductRelated: float = Form(...),
    ProductRelated_Duration: float = Form(...),
    BounceRates: float = Form(...),
    ExitRates: float = Form(...),
    PageValues: float = Form(...),
    SpecialDay: float = Form(...),
    Month: int = Form(...),
    OperatingSystems: int = Form(...),
    Browser: int = Form(...),
    Region: int = Form(...),
    TrafficType: int = Form(...),
    VisitorType: str = Form(...),
    Weekend: int = Form(...)
):
    form_data = ShoppingData(
        Administrative=Administrative,
        Administrative_Duration=Administrative_Duration,
        Informational=Informational,
        Informational_Duration=Informational_Duration,
        ProductRelated=ProductRelated,
        ProductRelated_Duration=ProductRelated_Duration,
        BounceRates=BounceRates,
        ExitRates=ExitRates,
        PageValues=PageValues,
        SpecialDay=SpecialDay,
        Month=Month,
        OperatingSystems=OperatingSystems,
        Browser=Browser,
        Region=Region,
        TrafficType=TrafficType,
        VisitorType=VisitorType,
        Weekend=Weekend
    )

    prediction_result = predict_revenue(form_data)
    result_text = "Will Purchase ✅" if prediction_result else "No Purchase ❌"

    return templates.TemplateResponse("result.html", {
        "request": request,
        "prediction": result_text
    })

# JSON API routes
@app.get("/api")
def root():
    return {"message": "Welcome to the Shopping Revenue Prediction API"}

@app.post("/predict", response_model=Prediction)
def predict(data: ShoppingData):
    result = predict_revenue(data)
    return Prediction(prediction=result)

# Templates
templates = Jinja2Templates(directory="app/templates")

# AWS Lambda handler
handler = Mangum(app)
