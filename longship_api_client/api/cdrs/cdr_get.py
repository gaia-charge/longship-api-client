from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cdr_dto import CdrDto
from ...models.longship_error import LongshipError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    exclude_charging_periods: bool | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["excludeChargingPeriods"] = exclude_charging_periods

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/v1/cdrs/{id}",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CdrDto | LongshipError | None:
    if response.status_code == 200:
        response_200 = CdrDto.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = LongshipError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = LongshipError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = LongshipError.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = LongshipError.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CdrDto | LongshipError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    exclude_charging_periods: bool | Unset = UNSET,
) -> Response[CdrDto | LongshipError]:
    """Gets the cdr.

     Gets the cdr base on the id.

    Args:
        id (str):
        exclude_charging_periods (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CdrDto | LongshipError]
    """

    kwargs = _get_kwargs(
        id=id,
        exclude_charging_periods=exclude_charging_periods,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    exclude_charging_periods: bool | Unset = UNSET,
) -> CdrDto | LongshipError | None:
    """Gets the cdr.

     Gets the cdr base on the id.

    Args:
        id (str):
        exclude_charging_periods (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CdrDto | LongshipError
    """

    return sync_detailed(
        id=id,
        client=client,
        exclude_charging_periods=exclude_charging_periods,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    exclude_charging_periods: bool | Unset = UNSET,
) -> Response[CdrDto | LongshipError]:
    """Gets the cdr.

     Gets the cdr base on the id.

    Args:
        id (str):
        exclude_charging_periods (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CdrDto | LongshipError]
    """

    kwargs = _get_kwargs(
        id=id,
        exclude_charging_periods=exclude_charging_periods,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    exclude_charging_periods: bool | Unset = UNSET,
) -> CdrDto | LongshipError | None:
    """Gets the cdr.

     Gets the cdr base on the id.

    Args:
        id (str):
        exclude_charging_periods (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CdrDto | LongshipError
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            exclude_charging_periods=exclude_charging_periods,
        )
    ).parsed
