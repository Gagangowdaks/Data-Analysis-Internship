import json
import re

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from train_vanna import vn

app = FastAPI(title="W6D4 Vanna SQL Analyst API")


class SQLQuestion(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@app.get("/")
def health():
    return {"status": "running", "service": "Vanna SQL Analyst"}


@app.post("/cia/sql-analyst")
def sql_analyst(request: SQLQuestion):
    try:
        sql = vn.generate_sql(request.question)

        if not sql:
            raise HTTPException(status_code=400, detail="SQL generation failed")

        sql = sql.strip()

        if not re.match(r"^(SELECT|WITH)\b", sql, re.IGNORECASE):
            raise HTTPException(status_code=400, detail="Only SELECT queries are allowed")

        if ";" in sql.rstrip(";"):
            raise HTTPException(status_code=400, detail="Multiple SQL statements are not allowed")

        if re.search(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|REPLACE|ATTACH|DETACH|PRAGMA)\b", sql, re.IGNORECASE):
            raise HTTPException(status_code=400, detail="Unsafe SQL operation blocked")

        result = vn.run_sql(sql)

        return {
            "question": request.question,
            "sql": sql,
            "rows": json.loads(result.to_json(orient="records"))
        }

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
