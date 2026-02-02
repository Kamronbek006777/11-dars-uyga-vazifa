from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import FastAPI , Depends, Form, UploadFile
from fastapi.staticfiles import StaticFiles
import uvicorn
from database import Base ,  engine , get_db, MEDIA_DIR
from schemas import * 
import crud


app = FastAPI()
app.mount(f"/{MEDIA_DIR}", StaticFiles(directory="media"), name="media")

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
        


@app.on_event("startup")
async def startup_event():
    await init_db()
    

@app.get("/", response_model=dict)
async def hello():
    return {"message": "Hello world!"}


@app.get("/company/",response_model=list[CompanyResponse])
async def read_companys(db:AsyncSession = Depends(get_db)):
    return await crud.read_company(db)


@app.post("/company",response_model=CompanyResponse)
async def create_company_end(company  : CompanyCreate, db:AsyncSession = Depends(get_db)):
    return await crud.create_company(company, db)


@app.get("/company/{company_id}",response_model=CompanyResponse)
async def read_company(company_id : int ,db:AsyncSession = Depends(get_db)):
    return await crud.read_company_from_id(company_id , db)


@app.put("/company/{company_id}",response_model=CompanyResponse)
async def update_company(company_id : int, company  : CompanyCreate ,db:AsyncSession = Depends(get_db)):
    return await crud.update_company(company_id, company , db)


@app.delete("/company/{company_id}",response_model=None)
async def delete_company(company_id : int ,db:AsyncSession = Depends(get_db)):
    return await crud.delete_company(company_id , db)



@app.post("/building/",response_model=BuildingResponse)
async def create_building_endpoint(
    name: str = Form(...),
    address: str = Form(...),
    company_id: int = Form(...),
    image: UploadFile = None,
    sertificate: UploadFile = None,
    db: AsyncSession = Depends(get_db)
):
    building_data = BuildingCreate(
        name=name,
        address = address,
        company_id=company_id
    )
    return await crud.create_building(building_data, db, image, sertificate)        





if __name__ == "__main__":
    uvicorn.run(app)
