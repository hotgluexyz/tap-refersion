# tap-refersion

`tap-refersion` is a Singer tap for [Refersion](https://www.refersion.com/), an affiliate and referral marketing platform.

Built with the [Hotglue Singer SDK](https://github.com/hotgluexyz/HotglueSingerSDK) for Singer Taps. Data is synced via the [Refersion GraphQL API](https://www.refersion.dev/reference/graphql-getting-started).

## Installation

```bash
pip install tap-refersion
```

Or install directly from the repository:

```bash
pip install git+https://github.com/hotgluexyz/tap-refersion.git
```

## Configuration

### Accepted Config Options

| Setting   | Required | Description                                                    |
|-----------|----------|----------------------------------------------------------------|
| `access_token` | Yes      | Refersion GraphQL API token (generate from Refersion profile) |
| `start_date` | Yes   | The earliest record date to sync (ISO 8601 / datetime format)  |

Example `config.json`:

```json
{
  "access_token": "your_refersion_graphql_token",
  "start_date": "2024-01-01T00:00:00Z"
}
```

A full list of supported settings and capabilities for this tap is available by running:

```bash
tap-refersion --about
```

### Configure using environment variables

This Singer tap will automatically import any environment variables within the working directory's
`.env` if the `--config=ENV` is provided, so that config values will be used when a matching
environment variable is set either in the terminal context or in the `.env` file.

### Source Authentication and Authorization

This tap uses the Refersion GraphQL API with token authentication. Generate a GraphQL token from your Refersion account (Profile → Your GraphQL Token → Generate New Token). The token is sent in the `X-Refersion-Key` header.

## Supported Streams

| Stream        | Replication key | Description                                      |
|---------------|-----------------|--------------------------------------------------|
| `affiliates`  | `created`       | List of client affiliates from Refersion         |
| `conversions` | `created`       | List of conversions (orders, commissions, etc.)   |

## Usage

You can run `tap-refersion` by itself or in a pipeline.

### Executing the Tap Directly

```bash
tap-refersion --version
tap-refersion --help
tap-refersion --config CONFIG --discover > ./catalog.json
tap-refersion --config CONFIG --catalog CATALOG > ./data.singer
```

## Developer Resources

### Initialize your Development Environment

```bash
pipx install poetry
poetry install
```

### Create and Run Tests

Create tests within the `tap_refersion/tests` subfolder and then run:

```bash
poetry run pytest
```

You can also test the `tap-refersion` CLI interface directly using `poetry run`:

```bash
poetry run tap-refersion --help
```
