from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name:str = 'FastApi Shop'
    debug: bool = True
    database_url: str = 'sqlite:///db.sqlite3'

    cors_origins: list[str] = ['*']

    static_dir: str = 'static'
    images_dir: str = 'static/images'

    model_config = SettingsConfigDict(
        env_file = '.env',
    )

settings = Settings()