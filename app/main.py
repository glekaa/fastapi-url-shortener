from fastapi import FastAPI, HTTPException
from sqlalchemy import select

from app.models import DbSession, ShortUrl

from .schemas import CreateUpdateShortUrl, RetrieveShortUrl, RetrieveShortUrlStatistics

app = FastAPI()


@app.post("/shorten", status_code=201)
async def create_short_url(
    url_payload: CreateUpdateShortUrl, db: DbSession
) -> RetrieveShortUrl:
    url_obj = ShortUrl(url=str(url_payload.url))
    db.add(url_obj)
    await db.commit()
    await db.refresh(url_obj)
    return url_obj


@app.get("/shorten/{short_code}")
async def retrieve_short_url(short_code: str, db: DbSession) -> RetrieveShortUrl:
    query = select(ShortUrl).where(ShortUrl.short_code == short_code)
    url_obj = await db.scalar(query)

    if url_obj is None:
        raise HTTPException(404, "URL not found")

    url_obj.access_count += 1
    await db.commit()
    await db.refresh(url_obj)
    return url_obj


@app.put("/shorten/{short_code}")
async def update_short_url(
    short_code: str, url_payload: CreateUpdateShortUrl, db: DbSession
) -> RetrieveShortUrl:
    query = select(ShortUrl).where(ShortUrl.short_code == short_code)
    url_obj = await db.scalar(query)

    if url_obj is None:
        raise HTTPException(404, "URL not found")

    url_obj.url = str(url_payload.url)
    await db.commit()
    await db.refresh(url_obj)
    return url_obj


@app.delete("/shorten/{short_code}", status_code=204)
async def delete_short_url(short_code: str, db: DbSession):
    query = select(ShortUrl).where(ShortUrl.short_code == short_code)
    url_obj = await db.scalar(query)

    if url_obj is None:
        raise HTTPException(404, "URL not found")

    await db.delete(url_obj)


@app.get("/shorten/{short_code}/stats")
async def get_url_statistics(
    short_code: str, db: DbSession
) -> RetrieveShortUrlStatistics:
    query = select(ShortUrl).where(ShortUrl.short_code == short_code)
    url_obj = await db.scalar(query)

    if url_obj is None:
        raise HTTPException(404, "URL not found")

    return url_obj
