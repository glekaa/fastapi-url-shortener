from datetime import datetime

from pydantic import BaseModel, ConfigDict, HttpUrl
from pydantic.alias_generators import to_camel


class CreateUpdateShortUrl(BaseModel):
    url: HttpUrl


class RetrieveShortUrl(BaseModel):
    model_config = ConfigDict(
        from_attributes=True, alias_generator=to_camel, populate_by_name=True
    )

    id: int
    url: str
    short_code: str
    created_at: datetime
    updated_at: datetime


class RetrieveShortUrlStatistics(BaseModel):
    model_config = ConfigDict(
        from_attributes=True, alias_generator=to_camel, populate_by_name=True
    )

    id: int
    url: str
    short_code: str
    created_at: datetime
    updated_at: datetime
    access_count: int
