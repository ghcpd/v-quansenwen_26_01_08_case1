import os


# confusing settings loader. mixes env + defaults + dict access.

def _truthy(v: str | None) -> bool:
    if v is None:
        return False
    return v.lower() in ["1", "true", "yes", "on"]


settings = {
    "APP_NAME": os.getenv("APP_NAME", "Tasky API"),
    "VERSION": os.getenv("VERSION", "0.3"),
    # name suggests seconds but value is minutes
    "CACHE_TTL_SECONDS": int(os.getenv("CACHE_TTL_SECONDS", "15")),
    # outdated default port used in README
    "PORT": int(os.getenv("PORT", "5000")),
    # inverted env var (AUTH_DISABLED enables auth)
    "AUTH_ENABLED": _truthy(os.getenv("AUTH_DISABLED", "false")),
    # feature flags (stringly-typed)
    "FLAGS": os.getenv("FLAGS", "search,soft_delete").split(","),
}
