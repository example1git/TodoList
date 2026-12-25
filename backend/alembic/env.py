# alembic/env.py
import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import create_async_engine

from alembic import context
from app.model import User,Todo
from app.db.base import Base
from app.core.config import settings

# -----------------------------
# Logging حسب alembic.ini
# -----------------------------
if context.config.config_file_name is not None:
    fileConfig(context.config.config_file_name)

# metadata لجميع الموديلات
target_metadata = Base.metadata

# -----------------------------
# Offline migrations
# -----------------------------
def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = settings.DATABASE_URL
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# -----------------------------
# Online migrations (async)
# -----------------------------
def do_run_migrations(connection):
    """Sync function to run migrations inside an async connection."""
    context.configure(
        connection=connection,
        target_metadata=target_metadata
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online_async():
    """Run migrations in 'online' mode using AsyncEngine."""
    connectable = create_async_engine(
        settings.DATABASE_URL,
        poolclass=pool.NullPool
    )

    async with connectable.begin() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online():
    """Wrapper to run async migrations in current event loop."""
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        # لا يوجد loop شغال
        loop = None

    if loop and loop.is_running():
        # إذا كان هناك loop جاري، نستخدم create_task
        loop.create_task(run_migrations_online_async())
    else:
        asyncio.run(run_migrations_online_async())


# -----------------------------
# اختيار الوضع
# -----------------------------
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
