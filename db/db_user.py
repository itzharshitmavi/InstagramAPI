from db.models import DbUser
from routers.schemas import UserBase
from sqlalchemy.orm.session import Session

def create_user(db: Session, request: UserBase):
  new_user = DbUser(
    username = request.username,
    emial = request.email,
    passworld = request.password
  )
  db.add(new_user)
  db.commit()
  db.refresh(new_user)
  return new_user