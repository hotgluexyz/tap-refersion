"""Stream type classes for tap-refersion."""

from hotglue_singer_sdk import typing as th

from tap_refersion.client import RefersionGraphQLStream


class AffiliatesStream(RefersionGraphQLStream):
    """Affiliates stream – list of client affiliates from Refersion GraphQL."""

    name = "affiliates"
    replication_key = "created"

    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("status", th.StringType),
        th.Property("created", th.StringType),
        th.Property("updated", th.StringType),
        th.Property("last_login", th.StringType),
        th.Property("last_conversion", th.StringType),
        th.Property("first_name", th.StringType),
        th.Property("last_name", th.StringType),
        th.Property("company", th.StringType),
        th.Property("email", th.StringType),
        th.Property("paypal_email", th.StringType),
        th.Property("address1", th.StringType),
        th.Property("address2", th.StringType),
        th.Property("city", th.StringType),
        th.Property("state", th.StringType),
        th.Property("zip", th.StringType),
        th.Property("country", th.StringType),
        th.Property("registered_ip", th.StringType),
        th.Property("phone_number", th.StringType),
        th.Property("unique_merchant_id", th.StringType),
        th.Property("name", th.StringType),
        th.Property("address", th.StringType),
        th.Property("rfsn_parameter", th.StringType),
        th.Property("registration_source", th.StringType),
    ).to_dict()


class ConversionsStream(RefersionGraphQLStream):
    """Conversions stream – list of conversions from Refersion GraphQL."""

    name = "conversions"
    replication_key = "created"

    schema = th.PropertiesList(
        th.Property("id", th.IntegerType),
        th.Property("created", th.StringType),
        th.Property("status", th.StringType),
        th.Property("denied_reason_code", th.StringType),
        th.Property("type", th.StringType),
        th.Property("is_recurring", th.BooleanType),
        th.Property("total_items", th.IntegerType),
        th.Property("total", th.StringType),
        th.Property("commission_total", th.StringType),
        th.Property("commissionable_amount", th.StringType),
        th.Property("currency", th.StringType),
        th.Property("is_test_conversion", th.BooleanType),
        th.Property("payment_status", th.StringType),
        th.Property("updated", th.StringType),
        th.Property("customer_name", th.StringType),
        th.Property("customer_email", th.StringType),
        th.Property("affiliate_id", th.IntegerType),
        th.Property("offer_id", th.IntegerType),
        th.Property("payment_id", th.IntegerType),
        th.Property("order_id", th.StringType),
        th.Property("subscription_id", th.StringType),
        th.Property("reason", th.StringType),
        th.Property("notes", th.StringType),
        th.Property("product_names", th.ArrayType(th.StringType)),
    ).to_dict()
