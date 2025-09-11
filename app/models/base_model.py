import datetime as _dt
import sqlalchemy as _sql
import uuid
from sqlalchemy.dialects.postgresql import UUID

class BaseModel:
    id = _sql.Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    created_at = _sql.Column(
        _sql.DateTime(timezone=True),
        default=_dt.datetime.utcnow,
        nullable=False
    )

    created_by_user_id = _sql.Column(
        UUID(as_uuid=True),
        nullable=True
    )

    updated_at = _sql.Column(
        _sql.DateTime(timezone=True),
        default=_dt.datetime.utcnow,
        onupdate=_dt.datetime.utcnow,
        nullable=False
    )

    updated_by_user_id = _sql.Column(
        UUID(as_uuid=True),
        nullable=True
    )

    deleted_at = _sql.Column(
        _sql.DateTime(timezone=True),
        nullable=True
    )

    last_modified_by_user_id = _sql.Column(
       UUID(as_uuid=True),
       nullable=True
    )