from fastapi import APIRouter,Depends,HTTPException,status
from db.connection import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert,update
from db.models import  Refresh
from argon2 import PasswordHasher
from schemas.classes import User_class,OtpSchema
from db.models import User
from sqlalchemy.exc import IntegrityError
from services.otp import send_otp_to_user
from db.redis import delete_otp
ph = PasswordHasher()
route = APIRouter()



@route.post("/add_user", status_code= status.HTTP_201_CREATED)
async def add_user(input: User_class, db: AsyncSession = Depends(get_db)):
    hash = ph.hash(input.password.get_secret_value())
    input.email = input.email.lower()
    input.password = hash
    try:
        query = await db.execute(insert(User).values(**input.model_dump()).returning(User))
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE, detail=f' Username or email {input.username}/{input.email} already taken')
    result = query.scalars().first()
    dict_result = {
        'username': result.username,
        'email': result.email,
        'password': result.password
    }
    await db.commit()
    return dict_result

@route.post('/otp', status_code= status.HTTP_202_ACCEPTED)
async def validate_otp(input: OtpSchema):
    remove = await delete_otp(input.email.lower(),input.otp)
    if remove == 0:
        raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE, detail= f'wrong otp')
    return {'status': 'successful'}