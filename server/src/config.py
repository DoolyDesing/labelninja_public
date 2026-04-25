from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

# ---- ENV окружение переменных среды ----
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"

# ----- Настройки сервера -----
class Settings_server(BaseSettings):
	API_KEY: str		#
	IP_ADDRESS: str	# Импортируется из
	PORT: int 			# 			ENV
	DEBUG: bool			#

	model_config = SettingsConfigDict(
		env_file=ENV_FILE, 
		env_file_encoding="utf-8",
		extra="ignore"
	)
settings_server = Settings_server()

# ----- Настройка базы данных -----
class Settings_db(BaseSettings):
	DB_HOST: str
	DB_PORT: str
	DB_USER: str
	DB_PASS: str
	DB_NAME: str

	model_config = SettingsConfigDict(
		env_file=ENV_FILE, 
		env_file_encoding="utf-8",
		extra="ignore"
	)

	@property
	def DATABASE_URL_asyncpg(self):
		# postgresql+asyncpg://user:password@localhost:5432/labelninja_db
		return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
	
	# @property
	# def DATABASE_URL_psycopg(self):
	# 	# postgresql+psycopg://user:password@localhost:5432/labelninja_db
	# 	return f"postgresql+psycopg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
	
settings_db = Settings_db()
