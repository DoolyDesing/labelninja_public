import httpx
from config import settings


async def get_admins():
	async with httpx.AsyncClient(base_url=settings.INTERNAL_URL) as client:
		res = await client.get(
			url="/users/",
			params={"role": "admin"},
			headers=settings.AUTH_HEADERS
		)
		if res.status_code == 200:
			users = res.json()
			return users
		else:
			pass