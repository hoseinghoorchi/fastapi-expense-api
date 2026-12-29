from fastapi import FastAPI,Query,status,HTTPException,Path,Form,Body,File,UploadFile
from typing import Annotated, List, Optional
from fastapi.responses import JSONResponse


hazineh_ha = []

app = FastAPI()



@app.post("/hazineh")
def create_hazineh( amount: int, description: str,):
    max_id = 0
    for item in hazineh_ha:
        if item["id"] > max_id:
            max_id = item["id"]
            
    new_id = max_id + 1
    
    new_hazineh = {"id": new_id, "amount": amount, "description": description}
    hazineh_ha.append(new_hazineh)
    return JSONResponse(
        content={"message": "Hazineh created successfully!", "hazineh": new_hazineh},
        status_code=status.HTTP_201_CREATED
    )


@app.get("/hazineh")
def get_hazineh_list():
    return hazineh_ha

@app.get("/hazineh/{id}")
def get_hazineh_detail(id: int ):
    for hazineh in hazineh_ha:
        if hazineh["id"] == id:
            return JSONResponse(content=hazineh, status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hazineh not found")

@app.put("/hazineh/{id}")
def update_hazineh(id: int , amount: float, description: str):
    for item in hazineh_ha:
        if item["id"] == id:
            item["amount"] = amount
            item["description"] = description
            return JSONResponse(content={"message": "Hazineh updated successfully!", "hazineh": item}, status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hazineh not found")


@app.delete("/hazineh/{id}")
def delete_hazineh(id: int = Path(alias="id")):
    for item in hazineh_ha:
        if item["id"] == id:
            hazineh_ha.remove(item)
            return JSONResponse(content={"message": "Hazineh deleted successfully!"}, status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Hazineh not found")