from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context



# IMPORTANT: import all models so Base.metadata is populated
from day5.app.models import models # noqa: F401

from day5.app.configs.env import settings_config
from day5.app.models.base import Base

# Alembic Config object
config = context.config

# Setup Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = settings_config()
config.set_main_option("sqlalchemy.url", settings.database_url)

# Metadata for 'autogenerate'
target_metadata = Base.metadata

# Load settings
settings = settings_config()


def get_url() -> str:
    return settings.database_url


def run_migrations_offline() -> None:
    context.configure(
        url=get_url(),  # lấy từ .env
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = engine_from_config(
        {
            **config.get_section(config.config_ini_section, {}),
            "sqlalchemy.url": get_url(),
        },
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()



if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()