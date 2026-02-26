"""GraphQL client and base stream for Refersion API."""

from typing import Any, List, Optional

import pendulum
from hotglue_singer_sdk.streams import GraphQLStream

from tap_refersion.auth import RefersionAuthenticator

# Refersion GraphQL endpoint (see https://www.refersion.dev/reference/graphql-getting-started)
REFERSION_GRAPHQL_URL = "https://graphql.refersion.com/"


class RefersionGraphQLStream(GraphQLStream):
    """Base stream for Refersion GraphQL API.

    The GraphQL selection set is built from the catalog: only selected fields
    are requested.

    Pagination uses limit/offset as supported by the Refersion GraphQL schema for
    list queries. See: https://www.refersion.dev/reference/graphql-pagination.
    """

    url_base = REFERSION_GRAPHQL_URL
    primary_keys = ["id"]
    page_size = 200

    @property
    def authenticator(self) -> RefersionAuthenticator:
        """Return the Refersion authenticator."""
        return RefersionAuthenticator.create_for_stream(self)

    def _selected_fields(self) -> List[str]:
        """Field names selected in the catalog (for GraphQL selection set)."""
        props = self.schema.get("properties", {})
        return [
            k for k in props
            if self.mask.get(("properties", k), True)
        ]

    def _replication_filter_param(self) -> Optional[str]:
        """API filter arg for this stream's replication_key (e.g. 'created' -> 'created_from')."""
        if not self.replication_key:
            return None
        return f"{self.replication_key}_from"

    @property
    def query(self) -> str:
        """Build GraphQL query from catalog-selected fields."""
        selection = " ".join(self._selected_fields())
        args = "limit: $limit, offset: $offset"
        var_decls = ["$limit: Int", "$offset: Int"]
        filter_param = self._replication_filter_param()
        if filter_param:
            args += f", {filter_param}: ${filter_param}"
            var_decls.append(f"${filter_param}: Int")
        variables = ", ".join(var_decls)
        return (
            f"query({variables}) {{ "
            f"{self.name}({args}) {{ {selection} }}"
            " }"
        )

    def _starting_replication_value_as_int(self, context: Optional[dict]) -> Optional[int]:
        """Bookmark as Unix timestamp for replication filter (API uses Int); uses SDK state."""
        if context is None or not self.replication_key:
            return None
        value: Any = self.get_starting_replication_key_value(context)
        if value is None:
            return None
        if isinstance(value, (int, float)):
            return int(value)
        s = str(value).strip()
        if s.lstrip("-").isdigit():
            return int(s)
        try:
            return int(pendulum.parse(s).timestamp())
        except (ValueError, TypeError):
            return None

    def get_url_params(
        self, context: Optional[dict], next_page_token: Optional[Any]
    ) -> dict[str, Any]:
        """GraphQL variables for pagination (limit/offset) and optional replication filter."""
        params: dict[str, Any] = {
            "limit": self.page_size,
            "offset": next_page_token if next_page_token is not None else 0,
        }
        filter_param = self._replication_filter_param()
        if filter_param:
            params[filter_param] = self._starting_replication_value_as_int(context)
        return params

    def get_next_page_token(
        self, response, previous_token: Optional[Any]
    ) -> Optional[Any]:
        """Next page is offset + page_size if we got a full page."""
        data = response.json()
        records = data.get("data", {}).get(self.name) or []
        if len(records) < self.page_size:
            return None
        return (previous_token or 0) + len(records)
