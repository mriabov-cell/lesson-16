
class TableGenerator:
    @staticmethod
    def create_sql(table_name: str, fields: dict) -> str:
        cols = ", ".join(f"{col} {dtype}" for col, dtype in fields.items())
        return f"CREATE TABLE IF NOT EXISTS {table_name} ({cols});"

sql = TableGenerator.create_sql("readers", {
    "id": "INTEGER PRIMARY KEY",
    "full_name": "TEXT NOT NULL",
    "is_blocked": "INTEGER DEFAULT 0"
})
print(sql)