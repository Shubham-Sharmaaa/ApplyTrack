from fastapi import APIRouter,status
from fastapi.exceptions import HTTPException
from models.application import ApplicationPost,ApplicationRead,ApplicationUpdate,Status

application_router = APIRouter()

application_storage: list[ApplicationRead] = []
curr_id =1

@application_router.post("/",status_code=status.HTTP_201_CREATED)
def create_application(application: ApplicationPost)->ApplicationRead:
    global curr_id
    application = ApplicationRead(id=curr_id,**application.model_dump())
    application_storage.append(application)
    curr_id+=1
    return application

@application_router.get("/",status_code=status.HTTP_200_OK)
def get_applications()->list[ApplicationRead]:
    return application_storage

@application_router.get("/stats",status_code=status.HTTP_200_OK)
def get_stats()->dict[str,int]:
    report = {s.value: 0 for s in Status}
    for app in application_storage:
        report[app.status.value]+=1
    return report

@application_router.get("/{id}",status_code=status.HTTP_200_OK)
def get_application(id:int)->ApplicationRead:
    for app in application_storage:
        if app.id ==id:
            return app
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND ,detail= "application not found")

@application_router.patch("/{id}",status_code=status.HTTP_200_OK)
def patch_application(id:int,application : ApplicationUpdate)->ApplicationRead:
    application = application.model_dump(exclude_unset=True)
    if not application:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,detail="bad input")
    for app in application_storage:
        if app.id == id:
            for k,v in application.items():
                setattr(app,k,v)
            return app
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="not found")

@application_router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_application(id :int)->None:
    for app in application_storage:
        if app.id == id:
            application_storage.remove(app)
            return 
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="not found")