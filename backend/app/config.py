"""
App configuration and environment variables validation
"""

from functools import lru_cache
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent # Parent directory definition (backend/)

class Settings(BaseSettings):
    """
    Flower settings. All variables include the "FLOWER_" prefix
    """
    
    model_config = SettingsConfigDict(
        env_file= BASE_DIR / ".env",  
        env_file_encoding="utf-8", 
        env_prefix="FLOWER_",
        frozen=True
        )
    
    data_path: Path = BASE_DIR / "data"
    
    # External programs paths. BioExcel products are used by default. Path definition is optional so the app can start without programs installed 
    gromacs_path: Path | None = None
    haddock_path: Path | None = None
#    pmx_path: Path | None = None
    
    cookies_key: SecretStr  # Login session cookies key
    
@lru_cache
def get_settings() -> Settings:
    return Settings() # type: ignore[call-arg]