import redis.asyncio as aioredis
from core.settings import settings
import json

#token_blacklist is for access tokens when logged out
#token_active is for refresh tokens that has not been used
token_blacklist = aioredis.StrictRedis(
    host= settings.REDIS_HOST,
    port= settings.REDIS_PORT,
    db=0,
    decode_responses= True
)
token_active = aioredis.StrictRedis(
    host= settings.REDIS_HOST,
    port= settings.REDIS_PORT,
    db=1,
    decode_responses=True
)

otp_redis = aioredis.StrictRedis(
    host= settings.REDIS_HOST,
    port = settings.REDIS_PORT,
    db=2,
    decode_responses=True

)
async def add_blacklist(jti: str) -> None:
    await token_blacklist.set(
        name=jti,
        value="blacklisted",
        ex= 600
    )

async def check_blacklist(jti: str):
    jti = await token_blacklist.get(name=jti)
    print(f'{jti} from redis')
    return jti

async def add_active(user_id: str,jti: str):
    key = f"refresh:{user_id}:{jti}"
    await token_active.set(name=key, value="active", ex=604800)
async def remove_active(user_id: str,jti: str):
    key = f'refresh:{user_id}:{jti}'
    exists = await token_active.delete(key)
    await add_blacklist(jti)
    return exists
async def remove_all_active(user_id: str):
    pattern = f'refresh:{user_id}:*'
    async for key in token_active.scan_iter(match=pattern):
        decoded_key = key if isinstance(key, str) else key.decode('utf-8')
        jti = decoded_key.split(':')[-1]
        await add_blacklist(jti)
        await remove_active(user_id,jti)
async def add_otp(email: str, otp: str):
    key = f'otp:{email}:{otp}'
    await otp_redis.set(
        name=key,
        value= "active",
        ex= 300
    )
async def delete_otp(email: str, otp: str):
    key = f'otp:{email}:{otp}'
    remove = await otp_redis.delete(key)
    return remove