import datetime
import typing

import sqlalchemy
import sqlalchemy.orm

intpk = typing.Annotated[int, sqlalchemy.orm.mapped_column(primary_key=True)]
userpk = typing.Annotated[
    int,
    sqlalchemy.orm.mapped_column(
        sqlalchemy.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    ),
]
created_at = typing.Annotated[
    datetime.datetime,
    sqlalchemy.orm.mapped_column(
        server_default=sqlalchemy.text("TIMEZONE('utc', now())")
    ),
]
updated_at = typing.Annotated[
    datetime.datetime,
    sqlalchemy.orm.mapped_column(
        server_default=sqlalchemy.text("TIMEZONE('utc', now())"),
        onupdate=datetime.datetime.utcnow,
    ),
]


class Base(sqlalchemy.orm.DeclarativeBase):
    pass
