from pydantic_settings import BaseSettings,SettingsConfigDict
# import os



class Settings(BaseSettings):
   database_password:str
   database_hostname :str 
   database_port:str
   database_name:str
   database_username:str
   secret_key:str
   algorithm:str
   ACCESS_TOKEN_EXPIRE_TIME :int

   model_config = SettingsConfigDict(env_file=".env")

settings = Settings() 




