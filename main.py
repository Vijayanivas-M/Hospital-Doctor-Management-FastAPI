from fastapi import FastAPI,Form,Request
from fastapi.responses import FileResponse,RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from database import *
from services import *

app = FastAPI()
app.mount("/static", StaticFiles(directory="frontend"), name="static")
templates = Jinja2Templates(directory="frontend")

@app.get('/')
def home():
    return FileResponse("frontend/index.html")

@app.post('/doctors')
def addDoctor(
    name:str=Form(...),
    specialization:str=Form(...),
    experience:int=Form(...),
    consultation_fee:float=Form(...),
    email:str=Form(...),
    availability:str=Form(...)
):
      doc = Doctor(name=name,specialization=specialization,experience=experience,consultation_fee=consultation_fee,email=email,availability=availability)
      add_doctors(doc)
      return RedirectResponse(url='/view',status_code=303)


@app.get('/view')
def viewDoctors(request: Request):
     docs = get_all_doctors()
     return templates.TemplateResponse(
          request=request,
          name="view.html",
          context={"doctor":docs}
     )

@app.get("/details/{id}")
def fetchDoctor(request: Request, id: int):
    doc = get_doctor_by_id(id)
    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={"doctor": doc}
    )

@app.post("/update/{id}")
def updateDoctor(
    id:int,
    name:str=Form(...),
    specialization:str=Form(...),
    experience:int=Form(...),
    consultation_fee:float=Form(...),
    email:str=Form(...),
    availability:str=Form(...)
):
     doc = Doctor(
        name=name,
        specialization=specialization,
        experience=experience,
        consultation_fee=consultation_fee,
        email=email,
        availability=availability
    )
     update_doctor(id,doc)
     return RedirectResponse(url="/view",status_code=303)

@app.post("/delete/{id}")
def deleteDoctor(id: int):
    delete_doctor(id)
    return RedirectResponse(url="/view", status_code=303)
