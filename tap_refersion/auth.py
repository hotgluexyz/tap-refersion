"""Refersion GraphQL API authentication."""

from hotglue_singer_sdk.authenticators import SimpleAuthenticator


class RefersionAuthenticator(SimpleAuthenticator):
    """Authenticator for Refersion GraphQL API (X-Refersion-Key header)."""

    @classmethod
    def create_for_stream(cls, stream) -> "RefersionAuthenticator":
        """Build authenticator with API key from tap config."""
        return cls(
            stream=stream,
            auth_headers={"X-Refersion-Key": stream.config["access_token"]},
        )
