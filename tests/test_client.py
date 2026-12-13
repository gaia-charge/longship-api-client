"""Regression tests for the hand-written ``longship.client.Longship`` wrapper.

These exercise the wrapper against a mocked HTTP transport so that a regenerated
``longship_api_client`` whose endpoint signatures drift (e.g. ``json_body`` -> ``body``)
fails here instead of at runtime in a published release.
"""

import asyncio
import json

import httpx
import pytest

from longship.client import Longship
from longship.errors import ChargepointNotFoundError

BASE_URL = "https://longship.test"
CHARGEPOINT_ID = "CP-001"


def _expected_schedule(max_power: int, min_power: int, number_of_phases: int) -> dict:
    return {
        "chargingRateUnit": "W",
        "chargingSchedulePeriod": [{"startPeriod": 0, "limit": max_power, "numberPhases": number_of_phases}],
        "startSchedule": "2000-01-01T00:00:00",
        "minChargingRate": min_power,
    }


@pytest.fixture
def mocked():
    """Return a ``Longship`` wired to an ``httpx.MockTransport`` plus the list of captured requests."""
    requests: list[httpx.Request] = []
    status_code = {"value": 200}

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(status_code["value"])

    Longship.instance = None
    longship = Longship(BASE_URL, "api-key", "ocp-key")
    longship._client.set_async_httpx_client(
        httpx.AsyncClient(base_url=BASE_URL, transport=httpx.MockTransport(handler))
    )
    yield longship, requests, status_code
    Longship.instance = None


def test_set_charge_point_max_power_posts_charging_profile(mocked):
    longship, requests, _ = mocked

    response = asyncio.run(
        longship.set_charge_point_max_power(CHARGEPOINT_ID, max_power=11000, min_power=1000, number_of_phases=3)
    )

    assert response.status_code == 200
    assert len(requests) == 1
    request = requests[0]
    assert request.method == "POST"
    assert request.url.path == f"/v1/chargepoints/{CHARGEPOINT_ID}/setchargingprofile"
    assert json.loads(request.content) == {
        "connectorId": 0,
        "csChargingProfiles": {
            "chargingProfileId": 1,
            "stackLevel": 1,
            "chargingProfilePurpose": "ChargePointMaxProfile",
            "chargingProfileKind": "Absolute",
            "chargingSchedule": _expected_schedule(11000, 1000, 3),
            # Not set by the wrapper: the generated model defaults recurrency_kind to DAILY (from the OpenAPI spec).
            "recurrencyKind": "Daily",
        },
    }


def test_set_transaction_max_power_posts_tx_profile(mocked):
    longship, requests, _ = mocked

    response = asyncio.run(
        longship.set_transaction_max_power(
            CHARGEPOINT_ID, connector_id=2, transaction_id=42, max_power=7400, min_power=1400, number_of_phases=1
        )
    )

    assert response.status_code == 200
    assert len(requests) == 1
    request = requests[0]
    assert request.method == "POST"
    assert request.url.path == f"/v1/chargepoints/{CHARGEPOINT_ID}/setchargingprofile"
    assert json.loads(request.content) == {
        "connectorId": 2,
        "csChargingProfiles": {
            "chargingProfileId": 2,
            "stackLevel": 2,
            "transactionId": 42,
            "chargingProfilePurpose": "TxProfile",
            "chargingProfileKind": "Absolute",
            "chargingSchedule": _expected_schedule(7400, 1400, 1),
            "recurrencyKind": "Daily",
        },
    }


def test_get_composite_schedule_posts_request(mocked):
    longship, requests, status_code = mocked
    # A 404 stops the wrapper right after the first request, so no message polling is needed.
    status_code["value"] = 404

    with pytest.raises(ChargepointNotFoundError):
        asyncio.run(longship.get_composite_schedule(CHARGEPOINT_ID, connector_id=1, duration=600))

    assert len(requests) == 1
    request = requests[0]
    assert request.method == "POST"
    assert request.url.path == f"/v1/chargepoints/{CHARGEPOINT_ID}/getcompositeschedule"
    assert json.loads(request.content) == {"connectorId": 1, "duration": 600, "chargingRateUnit": "W"}
