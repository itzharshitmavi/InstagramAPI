from fastapi import APIRouter, Depends
from sqlalchemy.orm.session import Session
from routers.schemas import UserBase, userDisplay
from db.database import get_db
from db import db_user

router = APIRouter(
  prefix='/user',
  tags=['user']
)
@router.post('', response_model = userDisplay)
def create_user(requset: UserBase, db: Session = Depends(get_db)):
  return db_user.create_user(db, requset)

