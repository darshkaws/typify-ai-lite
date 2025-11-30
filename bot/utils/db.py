import os
import logging
import mysql.connector
from mysql.connector import pooling

# Database configuration (generic / public defaults)
db_config = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASS"),
    "database": os.getenv("DB_NAME", "typify"),  # generic default
    "pool_name": "typify_pool",
    "pool_size": 5,
}

try:
    db_pool = pooling.MySQLConnectionPool(**db_config)
except Exception as e:
    logging.error(f"Error creating DB pool: {e}")
    db_pool = None


def get_db_connection():
    """Get a connection from the pool, or None if unavailable."""
    if db_pool is None:
        return None
    try:
        return db_pool.get_connection()
    except Exception as err:
        logging.error(f"DB Connection Error: {err}")
        return None


def get_user_id(discord_id, username, guild_id=None):
    """
    Get internal user ID or create the user if not present.

    This is a simplified public version:
    - Assumes presence of a 'users' table with:
      (id, discord_id, username, guild_id, opt_out)
    - Respects 'opt_out' flag.
    """
    conn = get_db_connection()
    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, opt_out FROM users WHERE discord_id = %s",
            (discord_id,),
        )
        user = cursor.fetchone()

        if user:
            if user.get("opt_out"):
                return None
            return user["id"]

        cursor.execute(
            "INSERT INTO users (discord_id, username, guild_id) VALUES (%s, %s, %s)",
            (discord_id, username, guild_id),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        conn.close()
