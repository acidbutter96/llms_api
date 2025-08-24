"""Alembic environment file.

Loads the database URL from app.config.environments.env with a fallback to
the DATABASE_URL environment variable or a local SQLite. Also exposes
target_metadata for autogenerate.
"""

from logging.config import fileConfig
import os

from alembic import context
from sqlalchemy import engine_from_config, pool

from app.config.environments import env
from app.database.sql import Base


# Alembic config
config = context.config

# Logging config from alembic.ini, if present
if config.config_file_name:
    fileConfig(config.config_file_name)

# Metadata for autogenerate
target_metadata = getattr(Base, "metadata", None)


def get_url() -> str:
    """Resolve the database URL.

    Priority: env.DATABASE_URL, then environment variable,
    otherwise local SQLite.
    """
    url = getattr(env, "DATABASE_URL", None)
    if url:
        return url
    return os.getenv("DATABASE_URL", "sqlite:///./db.sqlite3")


def run_migrations_offline() -> None:
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    configuration = config.get_section(config.config_ini_section) or {}
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
