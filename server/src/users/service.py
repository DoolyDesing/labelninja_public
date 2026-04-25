import io
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from labels.factory import render
from labels.models import LabelsModel
from schemas import LabelSchema
from users.schemas import RoleSchema, UserAddSchema
from users.models import UsersModel
from users.enums import StatusEnum
from exceptions import UserNotFound, UserAlreadyExists

async def add_user(session: AsyncSession, user: UserAddSchema):
	stmt = select(UsersModel).where(UsersModel.id == user.id)
	exist_user = await session.scalar(stmt)
	if exist_user:
		raise UserAlreadyExists()
	new_user = UsersModel(
		id = user.id,
		first_name = user.first_name,
		last_name = user.last_name,
		username = user.username
	)	#Не добавляем created_at updated_at и status, у них есть дефолт значения
	session.add(new_user)


async def get_users(session: AsyncSession, role):
	if role:
		stmt = select(UsersModel).where(UsersModel.role == role)
	else:
		stmt = select(UsersModel)
	users = await session.scalars(stmt)
	if not users:
			raise UserNotFound()
	return users.all()	

async def get_user(session: AsyncSession, id: int):
	stmt = select(UsersModel).where(UsersModel.id == id)
	user = await session.scalars(stmt)
	if not user:
		raise UserNotFound()
	return user.first()

async def update_role(session: AsyncSession, id: int, role: RoleSchema):
	stmt = select(UsersModel).where(UsersModel.id == id)
	user = await session.scalar(stmt)
	if not user:
		raise UserNotFound()
	user.role = role.value # КОММИТИМ В РОУТАХ!!!

async def delete_user(session: AsyncSession, id: int):
	stmt = select(UsersModel).where(UsersModel.id == id)
	user = await session.scalar(stmt)
	if not user:
			raise UserNotFound()
	await session.delete(user)

async def update_status(session: AsyncSession, id: int, status: StatusEnum):
	stmt = select(UsersModel).where(UsersModel.id == id)
	user = await session.scalar(stmt)
	if not user:
		raise UserNotFound()
	user.status = status.value # КОММИТИМ В РОУТАХ!!!

async def get_status(session: AsyncSession, id: int):
	stmt = select(UsersModel.status).where(UsersModel.id == id)
	status = await session.scalar(stmt)
	if not status:
		raise UserNotFound()
	return status

async def create_label(session: AsyncSession, id: int, label: LabelSchema):
	try:
		user = await session.get(UsersModel, id)
		if not user:
			raise UserNotFound()
		label_data = LabelsModel(
			user = user,

			size = label.size,
			topic = label.topic,
			barcode = label.barcode,
			extra_info = label.extra_info,
			styles = label.styles.model_dump() 
		)
		session.add(label_data)
		label = render(
			size = label.size,
			data = label
		)
		return io.BytesIO(label)
	except IntegrityError:
		pass
		# raise UserAlreadyExists

async def get_labels(session: AsyncSession, id: int):
	stmt = select(UsersModel).where(UsersModel.id == id)
	users = await session.scalars(stmt)
	labels = users.first().labels
	return labels