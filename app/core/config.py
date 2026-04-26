# from pydantic_settings import BaseSettings


# class Settings(BaseSettings):
#     # Database Config
#     db_username: str
#     db_password: str
#     db_hostname: str
#     db_port: str
#     db_name: str

#     # JWT Config
#     secret_key: str
#     algorithm: str
#     access_token_expire_minutes: int

#     class Config:
#         env_file = ".env"


# settings = Settings()



from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Database Config
    db_username: str
    db_password: str
    db_hostname: str
    db_port: str
    db_name: str

    # JWT Config
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()