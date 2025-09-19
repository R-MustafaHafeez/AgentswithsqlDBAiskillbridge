# import sqlite3, pathlib

# db = pathlib.Path(__file__).resolve().parents[1] / "sql_agent_class.db"
# seed = pathlib.Path(__file__).resolve().parents[1] / "sql_agent_seed.sql"

# print(f"Rebuilding DB at: {db}")
# sql = open(seed, "r").read()
# conn = sqlite3.connect(db.as_posix())
# conn.executescript(sql)
# conn.commit()
# conn.close()
# print("Done.")




import sqlalchemy
engine = sqlalchemy.create_engine("sqlite:///sql_agent_class.db")
with engine.connect() as conn:
    tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    print(tables)





# import sqlite3
# import pathlib

# # Paths
# base_dir = pathlib.Path(__file__).resolve().parent.parent
# db_path = base_dir / "sql_agent_class.db"
# seed_path = base_dir / "sql_agent_seed.sql"

# print(f"Rebuilding DB at: {db_path}")
# print(f"Using seed file: {seed_path}")

# # Read SQL seed
# with open(seed_path, "r") as f:
#     sql = f.read()

# # Create and seed the database
# conn = sqlite3.connect(db_path.as_posix())
# conn.executescript(sql)
# conn.commit()
# conn.close()
# print("Done.")

# Show tables for verification
# import sqlalchemy
# engine = sqlalchemy.create_engine(f"sqlite:///{db_path}")
# with engine.connect() as conn:
#     tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
#     print("Tables in DB:", tables)