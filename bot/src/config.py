from pydantic_settings import BaseSettings, SettingsConfigDict

from pathlib import Path

# ---- ENV окружение переменных среды ----
BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
	BOT_API_KEY: str
	INTERNAL_API_KEY: str
	INTERNAL_URL: str
	PROXY_URL: str
	@property
	def AUTH_HEADERS(self):
		return {
			"X-API-Key": self.INTERNAL_API_KEY
		}

	DEBUG: bool
	DEBUG_BOT_API_KEY: str

	model_config = SettingsConfigDict(
		env_file=ENV_FILE, 
		env_file_encoding="utf-8",
		extra="ignore"
	)
settings = Settings()