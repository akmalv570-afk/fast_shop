from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name:str = 'FastApi Shop'
    debug: bool = True
    database_url: str = 'sqlite:///db.sqlite3'
    cors_origins: list = ['*']
    static_dir: str = 'static'
    images_dir: str = 'static/images'

    class Config:
        env_file = '.env'

settings = Settings()