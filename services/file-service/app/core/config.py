from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str
    app_env: str
    debug: bool

    host: str
    port: int

    db_host: str
    db_port: int
    db_name: str
    db_user: str
    db_password: str

    secret_key: str
    jwt_algorithm: str

    log_level: str
    
    openai_api_key: str
    openai_model: str
    ollama_model: str
    ollama_model_phi: str
    num_predict: int
    temperature: float

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False
    )

settings = Settings()