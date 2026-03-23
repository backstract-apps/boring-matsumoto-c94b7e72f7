from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from middleware.application_middleware import default_dependency, testing_deployed_group32_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/agent-codeblock')
async def post_agent_codeblock(request: Request, query: schemas.PostAgentCodeblockQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_agent_codeblock(request, db, query.system_prompt, query.user_prompt)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/codeblock-testing')
async def post_codeblock_testing(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(testing_deployed_group32_dependency), protected_deps_2: dict = Depends(default_dependency)):
    try:
        return await service.post_codeblock_testing(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

