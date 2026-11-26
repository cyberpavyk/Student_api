from pydantic_settings import BaseSettings, SettingsConfigDict


class ConfigSettings(BaseSettings):
    db_host: str = "127.0.0.1"
    db_port: str = "5432"
    db_name: str = "students_api_db"
    db_password: str = "password"
    db_user: str = "postgres"
    debug: bool = True
    model_config = SettingsConfigDict(env_file=("deploy/.env", ".env"), extra="ignore")

    def urlconfig(self) -> str:
        db_url = (
            "postgresql+asyncpg://"
            + f"{self.db_user}:{self.db_password}@{self.db_host}"
            + f":{self.db_port}/{self.db_name}"
        )
        return db_url


config = ConfigSettings()

print(config.urlconfig())
