"""Refersion tap class."""

from typing import List

from hotglue_singer_sdk import Stream, Tap
from hotglue_singer_sdk import typing as th

from tap_refersion.streams import AffiliatesStream, ConversionsStream

STREAM_TYPES: List[type] = [
    AffiliatesStream,
    ConversionsStream,
]


class TapRefersion(Tap):
    """Refersion tap class."""

    name = "tap-refersion"

    config_jsonschema = th.PropertiesList(
        th.Property(
            "access_token",
            th.StringType,
            required=True,
            description="Refersion GraphQL API token (from Profile → Your GraphQL Token).",
        ),
        th.Property(
            "start_date",
            th.DateTimeType,
            required=True,
            description="The earliest record date to sync",
        ),
    ).to_dict()

    def discover_streams(self) -> List[Stream]:
        """Return a list of discovered streams."""
        return [stream_class(tap=self) for stream_class in STREAM_TYPES]


if __name__ == "__main__":
    TapRefersion.cli()
