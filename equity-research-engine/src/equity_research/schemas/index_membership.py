import pandera.pandas as pa

INDEX_MEMBERSHIP_SCHEMA = pa.DataFrameSchema(
    {
        "index_id": pa.Column(str, nullable=False),
        "ticker": pa.Column(
            str,
            checks=pa.Check.str_length(min_value=1),
            nullable=False,
        ),
        "event_type": pa.Column(
            str,
            checks=pa.Check.isin(["ADD", "REMOVE"]),
            nullable=False,
        ),
        "event_date": pa.Column(pa.DateTime, nullable=False),
        "announcement_date": pa.Column(
            pa.DateTime,
            nullable=True,
        ),
        "event_date_basis": pa.Column(
            str,
            checks=pa.Check.isin([
                "SOURCE_DATE_UNVERIFIED",
                "ASSUMED_EFFECTIVE",
                "VERIFIED_EFFECTIVE",
                "VERIFIED_ANNOUNCEMENT",
            ]),
            nullable=False,
        ),
        "source": pa.Column(str, nullable=False),
        "source_record_id": pa.Column(
            str,
            nullable=True,
        ),
        "source_url": pa.Column(str, nullable=True),
        "ingested_at": pa.Column(pa.DateTime, nullable=False),
    },
    strict=True,
    coerce=True,
)

def validate_index_membership_events(df):
    return INDEX_MEMBERSHIP_SCHEMA.validate(df)

import pandera.pandas as pa


INDEX_MEMBERSHIP_SNAPSHOT_SCHEMA = pa.DataFrameSchema(
    {
        "index_id": pa.Column(str, nullable=False),
        "ticker": pa.Column(
            str,
            checks=pa.Check.str_length(min_value=1),
            nullable=False,
        ),
        "retrieved_at": pa.Column(
            pa.DateTime,
            nullable=False,
        ),
        "snapshot_as_of_date": pa.Column(
            pa.DateTime,
            nullable=True,
        ),
        "source": pa.Column(str, nullable=False),
        "ingested_at": pa.Column(pa.DateTime, nullable=False),
    },
    strict=True,
    coerce=True,
)


def validate_index_membership_snapshot(df):
    """Validate the current index membership snapshot."""
    return INDEX_MEMBERSHIP_SNAPSHOT_SCHEMA.validate(df)