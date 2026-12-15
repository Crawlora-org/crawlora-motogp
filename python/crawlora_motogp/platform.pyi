from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelMotogpWorldStandingsResponseDoc = TypedDict('ModelMotogpWorldStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelMotogpObjectResponseDoc = TypedDict('ModelMotogpObjectResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelMotogpArrayResponseDoc = TypedDict('ModelMotogpArrayResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[list[dict[str, Any]]],
    'msg': NotRequired[str],
}, total=False)

MotogpBmwAwardResponse = ModelMotogpObjectResponseDoc
MotogpBmwAwardParams = TypedDict('MotogpBmwAwardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_year': Required[int],
}, total=False)

MotogpCategoriesResponse = ModelMotogpArrayResponseDoc
MotogpCategoriesParams = TypedDict('MotogpCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_uuid': NotRequired[str],
    'event_uuid': NotRequired[str],
}, total=False)

MotogpCircuitPolesResponse = ModelMotogpObjectResponseDoc
MotogpCircuitPolesParams = TypedDict('MotogpCircuitPolesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitRecordsResponse = ModelMotogpObjectResponseDoc
MotogpCircuitRecordsParams = TypedDict('MotogpCircuitRecordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circuit_uuid': Required[str],
}, total=False)

MotogpCircuitWinsResponse = ModelMotogpObjectResponseDoc
MotogpCircuitWinsParams = TypedDict('MotogpCircuitWinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpClassificationsResponse = ModelMotogpObjectResponseDoc
MotogpClassificationsParams = TypedDict('MotogpClassificationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'session_uuid': Required[str],
    'test': NotRequired[bool],
}, total=False)

MotogpContentCategoriesResponse = ModelMotogpArrayResponseDoc
MotogpContentCategoriesParams = TypedDict('MotogpContentCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventsResponse = ModelMotogpArrayResponseDoc
MotogpContentEventsParams = TypedDict('MotogpContentEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventResponse = ModelMotogpObjectResponseDoc
MotogpContentEventParams = TypedDict('MotogpContentEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MotogpLatestSessionResponse = ModelMotogpObjectResponseDoc
MotogpLatestSessionParams = TypedDict('MotogpLatestSessionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_legacy_id': NotRequired[Literal[-1, 1, 2, 3, 5, 7, 8, 9, 10, 19]],
    'event_kind': NotRequired[Literal['gp', 'test']],
}, total=False)

MotogpNextLiveSessionResponse = ModelMotogpObjectResponseDoc
MotogpNextLiveSessionParams = TypedDict('MotogpNextLiveSessionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MotogpEntryListResponse = ModelMotogpObjectResponseDoc
MotogpEntryListParams = TypedDict('MotogpEntryListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEntryGridOptionsResponse = ModelMotogpObjectResponseDoc
MotogpEntryGridOptionsParams = TypedDict('MotogpEntryGridOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MotogpEventFilesResponse = ModelMotogpObjectResponseDoc
MotogpEventFilesParams = TypedDict('MotogpEventFilesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEventsResponse = ModelMotogpArrayResponseDoc
MotogpEventsParams = TypedDict('MotogpEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_uuid': Required[str],
    'is_finished': NotRequired[bool],
}, total=False)

MotogpRidersResponse = ModelMotogpArrayResponseDoc
MotogpRidersParams = TypedDict('MotogpRidersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category_uuid': NotRequired[str],
}, total=False)

MotogpRiderResponse = ModelMotogpObjectResponseDoc
MotogpRiderParams = TypedDict('MotogpRiderParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MotogpRiderStatisticsResponse = ModelMotogpArrayResponseDoc
MotogpRiderStatisticsParams = TypedDict('MotogpRiderStatisticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

MotogpRiderStatsResponse = ModelMotogpObjectResponseDoc
MotogpRiderStatsParams = TypedDict('MotogpRiderStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

MotogpSeasonsResponse = ModelMotogpArrayResponseDoc
MotogpSeasonsParams = TypedDict('MotogpSeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

MotogpSessionsResponse = ModelMotogpArrayResponseDoc
MotogpSessionsParams = TypedDict('MotogpSessionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStandingsFilesResponse = ModelMotogpObjectResponseDoc
MotogpStandingsFilesParams = TypedDict('MotogpStandingsFilesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStartingGridResponse = ModelMotogpObjectResponseDoc
MotogpStartingGridParams = TypedDict('MotogpStartingGridParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_year': Required[int],
    'shortname': Required[str],
    'category_name': Required[str],
}, total=False)

MotogpTeamsResponse = ModelMotogpArrayResponseDoc
MotogpTeamsParams = TypedDict('MotogpTeamsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season_year': Required[int],
    'category_uuid': Required[str],
}, total=False)

MotogpTeamResponse = ModelMotogpObjectResponseDoc
MotogpTeamParams = TypedDict('MotogpTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

MotogpWorldStandingsResponse = ModelMotogpWorldStandingsResponseDoc
MotogpWorldStandingsParams = TypedDict('MotogpWorldStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['team', 'constructor', 'rider']],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

class MotogpGroup:
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardStreamParams]) -> BinaryIO: ...
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardTextResponseParams]) -> str: ...
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardDefaultParams]) -> MotogpBmwAwardResponse: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesDefaultParams]) -> MotogpCategoriesResponse: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesTextResponseParams]) -> str: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesDefaultParams]) -> MotogpCircuitPolesResponse: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsTextResponseParams]) -> str: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsDefaultParams]) -> MotogpCircuitRecordsResponse: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsTextResponseParams]) -> str: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsDefaultParams]) -> MotogpCircuitWinsResponse: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsStreamParams]) -> BinaryIO: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsTextResponseParams]) -> str: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsDefaultParams]) -> MotogpClassificationsResponse: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesTextResponseParams]) -> str: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesDefaultParams]) -> MotogpContentCategoriesResponse: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsStreamParams]) -> BinaryIO: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsTextResponseParams]) -> str: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsDefaultParams]) -> MotogpContentEventsResponse: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventStreamParams]) -> BinaryIO: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventTextResponseParams]) -> str: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventDefaultParams]) -> MotogpContentEventResponse: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionStreamParams]) -> BinaryIO: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionTextResponseParams]) -> str: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionDefaultParams]) -> MotogpLatestSessionResponse: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionStreamParams]) -> BinaryIO: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionTextResponseParams]) -> str: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionDefaultParams]) -> MotogpNextLiveSessionResponse: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListStreamParams]) -> BinaryIO: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListTextResponseParams]) -> str: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListDefaultParams]) -> MotogpEntryListResponse: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsTextResponseParams]) -> str: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsDefaultParams]) -> MotogpEntryGridOptionsResponse: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesStreamParams]) -> BinaryIO: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesTextResponseParams]) -> str: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesDefaultParams]) -> MotogpEventFilesResponse: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsDefaultParams]) -> MotogpEventsResponse: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersStreamParams]) -> BinaryIO: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersTextResponseParams]) -> str: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersDefaultParams]) -> MotogpRidersResponse: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderStreamParams]) -> BinaryIO: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderTextResponseParams]) -> str: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderDefaultParams]) -> MotogpRiderResponse: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsTextResponseParams]) -> str: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsDefaultParams]) -> MotogpRiderStatisticsResponse: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsStreamParams]) -> BinaryIO: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsTextResponseParams]) -> str: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsDefaultParams]) -> MotogpRiderStatsResponse: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsDefaultParams]) -> MotogpSeasonsResponse: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsStreamParams]) -> BinaryIO: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsTextResponseParams]) -> str: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsDefaultParams]) -> MotogpSessionsResponse: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesStreamParams]) -> BinaryIO: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesTextResponseParams]) -> str: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesDefaultParams]) -> MotogpStandingsFilesResponse: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridStreamParams]) -> BinaryIO: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridTextResponseParams]) -> str: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridDefaultParams]) -> MotogpStartingGridResponse: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsDefaultParams]) -> MotogpTeamsResponse: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamDefaultParams]) -> MotogpTeamResponse: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsTextResponseParams]) -> str: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsDefaultParams]) -> MotogpWorldStandingsResponse: ...

OperationId = Literal[
    'motogp-bmw-award',
    'motogp-categories',
    'motogp-circuit-poles',
    'motogp-circuit-records',
    'motogp-circuit-wins',
    'motogp-classifications',
    'motogp-content-categories',
    'motogp-content-events',
    'motogp-content-event',
    'motogp-latest-session',
    'motogp-next-live-session',
    'motogp-entry-list',
    'motogp-entry-grid-options',
    'motogp-event-files',
    'motogp-events',
    'motogp-riders',
    'motogp-rider',
    'motogp-rider-statistics',
    'motogp-rider-stats',
    'motogp-seasons',
    'motogp-sessions',
    'motogp-standings-files',
    'motogp-starting-grid',
    'motogp-teams',
    'motogp-team',
    'motogp-world-standings',
]

class CrawloraClient:
    motogp: MotogpGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-bmw-award'],
        params: MotogpBmwAwardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpBmwAwardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-categories'],
        params: MotogpCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-circuit-poles'],
        params: MotogpCircuitPolesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitPolesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-circuit-records'],
        params: MotogpCircuitRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitRecordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-circuit-wins'],
        params: MotogpCircuitWinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitWinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-classifications'],
        params: MotogpClassificationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpClassificationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-content-categories'],
        params: MotogpContentCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-content-events'],
        params: MotogpContentEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-content-event'],
        params: MotogpContentEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-latest-session'],
        params: MotogpLatestSessionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpLatestSessionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-next-live-session'],
        params: MotogpNextLiveSessionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpNextLiveSessionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-entry-list'],
        params: MotogpEntryListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEntryListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-entry-grid-options'],
        params: MotogpEntryGridOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEntryGridOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-event-files'],
        params: MotogpEventFilesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEventFilesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-events'],
        params: MotogpEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-riders'],
        params: MotogpRidersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRidersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-rider'],
        params: MotogpRiderParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-rider-statistics'],
        params: MotogpRiderStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderStatisticsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-rider-stats'],
        params: MotogpRiderStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-seasons'],
        params: MotogpSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpSeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-sessions'],
        params: MotogpSessionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpSessionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-standings-files'],
        params: MotogpStandingsFilesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpStandingsFilesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-starting-grid'],
        params: MotogpStartingGridParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpStartingGridResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-teams'],
        params: MotogpTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpTeamsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-team'],
        params: MotogpTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['motogp-world-standings'],
        params: MotogpWorldStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpWorldStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-bmw-award'],
        params: MotogpBmwAwardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpBmwAwardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-categories'],
        params: MotogpCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-circuit-poles'],
        params: MotogpCircuitPolesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitPolesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-circuit-records'],
        params: MotogpCircuitRecordsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitRecordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-circuit-wins'],
        params: MotogpCircuitWinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpCircuitWinsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-classifications'],
        params: MotogpClassificationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpClassificationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-content-categories'],
        params: MotogpContentCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-content-events'],
        params: MotogpContentEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-content-event'],
        params: MotogpContentEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpContentEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-latest-session'],
        params: MotogpLatestSessionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpLatestSessionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-next-live-session'],
        params: MotogpNextLiveSessionParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpNextLiveSessionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-entry-list'],
        params: MotogpEntryListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEntryListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-entry-grid-options'],
        params: MotogpEntryGridOptionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEntryGridOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-event-files'],
        params: MotogpEventFilesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEventFilesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-events'],
        params: MotogpEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-riders'],
        params: MotogpRidersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRidersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-rider'],
        params: MotogpRiderParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-rider-statistics'],
        params: MotogpRiderStatisticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderStatisticsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-rider-stats'],
        params: MotogpRiderStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpRiderStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-seasons'],
        params: MotogpSeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpSeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-sessions'],
        params: MotogpSessionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpSessionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-standings-files'],
        params: MotogpStandingsFilesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpStandingsFilesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-starting-grid'],
        params: MotogpStartingGridParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpStartingGridResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-teams'],
        params: MotogpTeamsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpTeamsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-team'],
        params: MotogpTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['motogp-world-standings'],
        params: MotogpWorldStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> MotogpWorldStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class MotoGPClient(CrawloraClient):
    def __enter__(self) -> MotoGPClient: ...
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardStreamParams]) -> BinaryIO: ...
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardTextResponseParams]) -> str: ...
    @overload
    def bmw_award(self, **params: Unpack[MotogpBmwAwardDefaultParams]) -> MotogpBmwAwardResponse: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[MotogpCategoriesDefaultParams]) -> MotogpCategoriesResponse: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesTextResponseParams]) -> str: ...
    @overload
    def circuit_poles(self, **params: Unpack[MotogpCircuitPolesDefaultParams]) -> MotogpCircuitPolesResponse: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsTextResponseParams]) -> str: ...
    @overload
    def circuit_records(self, **params: Unpack[MotogpCircuitRecordsDefaultParams]) -> MotogpCircuitRecordsResponse: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsStreamParams]) -> BinaryIO: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsTextResponseParams]) -> str: ...
    @overload
    def circuit_wins(self, **params: Unpack[MotogpCircuitWinsDefaultParams]) -> MotogpCircuitWinsResponse: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsStreamParams]) -> BinaryIO: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsTextResponseParams]) -> str: ...
    @overload
    def classifications(self, **params: Unpack[MotogpClassificationsDefaultParams]) -> MotogpClassificationsResponse: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesTextResponseParams]) -> str: ...
    @overload
    def content_categories(self, **params: Unpack[MotogpContentCategoriesDefaultParams]) -> MotogpContentCategoriesResponse: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsStreamParams]) -> BinaryIO: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsTextResponseParams]) -> str: ...
    @overload
    def content_events(self, **params: Unpack[MotogpContentEventsDefaultParams]) -> MotogpContentEventsResponse: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventStreamParams]) -> BinaryIO: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventTextResponseParams]) -> str: ...
    @overload
    def content_event(self, **params: Unpack[MotogpContentEventDefaultParams]) -> MotogpContentEventResponse: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionStreamParams]) -> BinaryIO: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionTextResponseParams]) -> str: ...
    @overload
    def latest_session(self, **params: Unpack[MotogpLatestSessionDefaultParams]) -> MotogpLatestSessionResponse: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionStreamParams]) -> BinaryIO: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionTextResponseParams]) -> str: ...
    @overload
    def next_live_session(self, **params: Unpack[MotogpNextLiveSessionDefaultParams]) -> MotogpNextLiveSessionResponse: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListStreamParams]) -> BinaryIO: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListTextResponseParams]) -> str: ...
    @overload
    def entry_list(self, **params: Unpack[MotogpEntryListDefaultParams]) -> MotogpEntryListResponse: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsTextResponseParams]) -> str: ...
    @overload
    def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsDefaultParams]) -> MotogpEntryGridOptionsResponse: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesStreamParams]) -> BinaryIO: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesTextResponseParams]) -> str: ...
    @overload
    def event_files(self, **params: Unpack[MotogpEventFilesDefaultParams]) -> MotogpEventFilesResponse: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[MotogpEventsDefaultParams]) -> MotogpEventsResponse: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersStreamParams]) -> BinaryIO: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersTextResponseParams]) -> str: ...
    @overload
    def riders(self, **params: Unpack[MotogpRidersDefaultParams]) -> MotogpRidersResponse: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderStreamParams]) -> BinaryIO: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderTextResponseParams]) -> str: ...
    @overload
    def rider(self, **params: Unpack[MotogpRiderDefaultParams]) -> MotogpRiderResponse: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsTextResponseParams]) -> str: ...
    @overload
    def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsDefaultParams]) -> MotogpRiderStatisticsResponse: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsStreamParams]) -> BinaryIO: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsTextResponseParams]) -> str: ...
    @overload
    def rider_stats(self, **params: Unpack[MotogpRiderStatsDefaultParams]) -> MotogpRiderStatsResponse: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[MotogpSeasonsDefaultParams]) -> MotogpSeasonsResponse: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsStreamParams]) -> BinaryIO: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsTextResponseParams]) -> str: ...
    @overload
    def sessions(self, **params: Unpack[MotogpSessionsDefaultParams]) -> MotogpSessionsResponse: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesStreamParams]) -> BinaryIO: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesTextResponseParams]) -> str: ...
    @overload
    def standings_files(self, **params: Unpack[MotogpStandingsFilesDefaultParams]) -> MotogpStandingsFilesResponse: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridStreamParams]) -> BinaryIO: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridTextResponseParams]) -> str: ...
    @overload
    def starting_grid(self, **params: Unpack[MotogpStartingGridDefaultParams]) -> MotogpStartingGridResponse: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsStreamParams]) -> BinaryIO: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsTextResponseParams]) -> str: ...
    @overload
    def teams(self, **params: Unpack[MotogpTeamsDefaultParams]) -> MotogpTeamsResponse: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[MotogpTeamDefaultParams]) -> MotogpTeamResponse: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsTextResponseParams]) -> str: ...
    @overload
    def world_standings(self, **params: Unpack[MotogpWorldStandingsDefaultParams]) -> MotogpWorldStandingsResponse: ...

class AsyncMotoGPClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMotoGPClient: ...
    motogp: _AsyncMotogpGroup
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardStreamParams]) -> BinaryIO: ...
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardTextResponseParams]) -> str: ...
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardDefaultParams]) -> MotogpBmwAwardResponse: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesDefaultParams]) -> MotogpCategoriesResponse: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesTextResponseParams]) -> str: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesDefaultParams]) -> MotogpCircuitPolesResponse: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsTextResponseParams]) -> str: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsDefaultParams]) -> MotogpCircuitRecordsResponse: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsTextResponseParams]) -> str: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsDefaultParams]) -> MotogpCircuitWinsResponse: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsStreamParams]) -> BinaryIO: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsTextResponseParams]) -> str: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsDefaultParams]) -> MotogpClassificationsResponse: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesTextResponseParams]) -> str: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesDefaultParams]) -> MotogpContentCategoriesResponse: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsTextResponseParams]) -> str: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsDefaultParams]) -> MotogpContentEventsResponse: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventStreamParams]) -> BinaryIO: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventTextResponseParams]) -> str: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventDefaultParams]) -> MotogpContentEventResponse: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionStreamParams]) -> BinaryIO: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionTextResponseParams]) -> str: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionDefaultParams]) -> MotogpLatestSessionResponse: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionStreamParams]) -> BinaryIO: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionTextResponseParams]) -> str: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionDefaultParams]) -> MotogpNextLiveSessionResponse: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListStreamParams]) -> BinaryIO: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListTextResponseParams]) -> str: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListDefaultParams]) -> MotogpEntryListResponse: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsTextResponseParams]) -> str: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsDefaultParams]) -> MotogpEntryGridOptionsResponse: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesStreamParams]) -> BinaryIO: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesTextResponseParams]) -> str: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesDefaultParams]) -> MotogpEventFilesResponse: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsDefaultParams]) -> MotogpEventsResponse: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersStreamParams]) -> BinaryIO: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersTextResponseParams]) -> str: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersDefaultParams]) -> MotogpRidersResponse: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderStreamParams]) -> BinaryIO: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderTextResponseParams]) -> str: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderDefaultParams]) -> MotogpRiderResponse: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsTextResponseParams]) -> str: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsDefaultParams]) -> MotogpRiderStatisticsResponse: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsTextResponseParams]) -> str: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsDefaultParams]) -> MotogpRiderStatsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsDefaultParams]) -> MotogpSeasonsResponse: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsTextResponseParams]) -> str: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsDefaultParams]) -> MotogpSessionsResponse: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesTextResponseParams]) -> str: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesDefaultParams]) -> MotogpStandingsFilesResponse: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridStreamParams]) -> BinaryIO: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridTextResponseParams]) -> str: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridDefaultParams]) -> MotogpStartingGridResponse: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsDefaultParams]) -> MotogpTeamsResponse: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamDefaultParams]) -> MotogpTeamResponse: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsTextResponseParams]) -> str: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsDefaultParams]) -> MotogpWorldStandingsResponse: ...

class _AsyncMotogpGroup:
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardStreamParams]) -> BinaryIO: ...
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardTextResponseParams]) -> str: ...
    @overload
    async def bmw_award(self, **params: Unpack[MotogpBmwAwardDefaultParams]) -> MotogpBmwAwardResponse: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[MotogpCategoriesDefaultParams]) -> MotogpCategoriesResponse: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesTextResponseParams]) -> str: ...
    @overload
    async def circuit_poles(self, **params: Unpack[MotogpCircuitPolesDefaultParams]) -> MotogpCircuitPolesResponse: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsTextResponseParams]) -> str: ...
    @overload
    async def circuit_records(self, **params: Unpack[MotogpCircuitRecordsDefaultParams]) -> MotogpCircuitRecordsResponse: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsStreamParams]) -> BinaryIO: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsTextResponseParams]) -> str: ...
    @overload
    async def circuit_wins(self, **params: Unpack[MotogpCircuitWinsDefaultParams]) -> MotogpCircuitWinsResponse: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsStreamParams]) -> BinaryIO: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsTextResponseParams]) -> str: ...
    @overload
    async def classifications(self, **params: Unpack[MotogpClassificationsDefaultParams]) -> MotogpClassificationsResponse: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesTextResponseParams]) -> str: ...
    @overload
    async def content_categories(self, **params: Unpack[MotogpContentCategoriesDefaultParams]) -> MotogpContentCategoriesResponse: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsTextResponseParams]) -> str: ...
    @overload
    async def content_events(self, **params: Unpack[MotogpContentEventsDefaultParams]) -> MotogpContentEventsResponse: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventStreamParams]) -> BinaryIO: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventTextResponseParams]) -> str: ...
    @overload
    async def content_event(self, **params: Unpack[MotogpContentEventDefaultParams]) -> MotogpContentEventResponse: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionStreamParams]) -> BinaryIO: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionTextResponseParams]) -> str: ...
    @overload
    async def latest_session(self, **params: Unpack[MotogpLatestSessionDefaultParams]) -> MotogpLatestSessionResponse: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionStreamParams]) -> BinaryIO: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionTextResponseParams]) -> str: ...
    @overload
    async def next_live_session(self, **params: Unpack[MotogpNextLiveSessionDefaultParams]) -> MotogpNextLiveSessionResponse: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListStreamParams]) -> BinaryIO: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListTextResponseParams]) -> str: ...
    @overload
    async def entry_list(self, **params: Unpack[MotogpEntryListDefaultParams]) -> MotogpEntryListResponse: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsTextResponseParams]) -> str: ...
    @overload
    async def entry_grid_options(self, **params: Unpack[MotogpEntryGridOptionsDefaultParams]) -> MotogpEntryGridOptionsResponse: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesStreamParams]) -> BinaryIO: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesTextResponseParams]) -> str: ...
    @overload
    async def event_files(self, **params: Unpack[MotogpEventFilesDefaultParams]) -> MotogpEventFilesResponse: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[MotogpEventsDefaultParams]) -> MotogpEventsResponse: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersStreamParams]) -> BinaryIO: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersTextResponseParams]) -> str: ...
    @overload
    async def riders(self, **params: Unpack[MotogpRidersDefaultParams]) -> MotogpRidersResponse: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderStreamParams]) -> BinaryIO: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderTextResponseParams]) -> str: ...
    @overload
    async def rider(self, **params: Unpack[MotogpRiderDefaultParams]) -> MotogpRiderResponse: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsStreamParams]) -> BinaryIO: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsTextResponseParams]) -> str: ...
    @overload
    async def rider_statistics(self, **params: Unpack[MotogpRiderStatisticsDefaultParams]) -> MotogpRiderStatisticsResponse: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsTextResponseParams]) -> str: ...
    @overload
    async def rider_stats(self, **params: Unpack[MotogpRiderStatsDefaultParams]) -> MotogpRiderStatsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[MotogpSeasonsDefaultParams]) -> MotogpSeasonsResponse: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsStreamParams]) -> BinaryIO: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsTextResponseParams]) -> str: ...
    @overload
    async def sessions(self, **params: Unpack[MotogpSessionsDefaultParams]) -> MotogpSessionsResponse: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesStreamParams]) -> BinaryIO: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesTextResponseParams]) -> str: ...
    @overload
    async def standings_files(self, **params: Unpack[MotogpStandingsFilesDefaultParams]) -> MotogpStandingsFilesResponse: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridStreamParams]) -> BinaryIO: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridTextResponseParams]) -> str: ...
    @overload
    async def starting_grid(self, **params: Unpack[MotogpStartingGridDefaultParams]) -> MotogpStartingGridResponse: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsStreamParams]) -> BinaryIO: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsTextResponseParams]) -> str: ...
    @overload
    async def teams(self, **params: Unpack[MotogpTeamsDefaultParams]) -> MotogpTeamsResponse: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[MotogpTeamDefaultParams]) -> MotogpTeamResponse: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsTextResponseParams]) -> str: ...
    @overload
    async def world_standings(self, **params: Unpack[MotogpWorldStandingsDefaultParams]) -> MotogpWorldStandingsResponse: ...

MotogpBmwAwardDefaultParams = TypedDict('MotogpBmwAwardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_year': Required[int],
}, total=False)

MotogpBmwAwardTextResponseParams = TypedDict('MotogpBmwAwardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_year': Required[int],
}, total=False)

MotogpBmwAwardStreamParams = TypedDict('MotogpBmwAwardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_year': Required[int],
}, total=False)

MotogpCategoriesDefaultParams = TypedDict('MotogpCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_uuid': NotRequired[str],
    'event_uuid': NotRequired[str],
}, total=False)

MotogpCategoriesTextResponseParams = TypedDict('MotogpCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_uuid': NotRequired[str],
    'event_uuid': NotRequired[str],
}, total=False)

MotogpCategoriesStreamParams = TypedDict('MotogpCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_uuid': NotRequired[str],
    'event_uuid': NotRequired[str],
}, total=False)

MotogpCircuitPolesDefaultParams = TypedDict('MotogpCircuitPolesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitPolesTextResponseParams = TypedDict('MotogpCircuitPolesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitPolesStreamParams = TypedDict('MotogpCircuitPolesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitRecordsDefaultParams = TypedDict('MotogpCircuitRecordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circuit_uuid': Required[str],
}, total=False)

MotogpCircuitRecordsTextResponseParams = TypedDict('MotogpCircuitRecordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circuit_uuid': Required[str],
}, total=False)

MotogpCircuitRecordsStreamParams = TypedDict('MotogpCircuitRecordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circuit_uuid': Required[str],
}, total=False)

MotogpCircuitWinsDefaultParams = TypedDict('MotogpCircuitWinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitWinsTextResponseParams = TypedDict('MotogpCircuitWinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpCircuitWinsStreamParams = TypedDict('MotogpCircuitWinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'circuit_uuid': Required[str],
    'category_name': Required[Literal['motogp', 'moto2', 'moto3', 'motoe']],
}, total=False)

MotogpClassificationsDefaultParams = TypedDict('MotogpClassificationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'session_uuid': Required[str],
    'test': NotRequired[bool],
}, total=False)

MotogpClassificationsTextResponseParams = TypedDict('MotogpClassificationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'session_uuid': Required[str],
    'test': NotRequired[bool],
}, total=False)

MotogpClassificationsStreamParams = TypedDict('MotogpClassificationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'session_uuid': Required[str],
    'test': NotRequired[bool],
}, total=False)

MotogpContentCategoriesDefaultParams = TypedDict('MotogpContentCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_year': Required[int],
}, total=False)

MotogpContentCategoriesTextResponseParams = TypedDict('MotogpContentCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_year': Required[int],
}, total=False)

MotogpContentCategoriesStreamParams = TypedDict('MotogpContentCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventsDefaultParams = TypedDict('MotogpContentEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventsTextResponseParams = TypedDict('MotogpContentEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventsStreamParams = TypedDict('MotogpContentEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_year': Required[int],
}, total=False)

MotogpContentEventDefaultParams = TypedDict('MotogpContentEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MotogpContentEventTextResponseParams = TypedDict('MotogpContentEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MotogpContentEventStreamParams = TypedDict('MotogpContentEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MotogpLatestSessionDefaultParams = TypedDict('MotogpLatestSessionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_legacy_id': NotRequired[Literal[-1, 1, 2, 3, 5, 7, 8, 9, 10, 19]],
    'event_kind': NotRequired[Literal['gp', 'test']],
}, total=False)

MotogpLatestSessionTextResponseParams = TypedDict('MotogpLatestSessionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_legacy_id': NotRequired[Literal[-1, 1, 2, 3, 5, 7, 8, 9, 10, 19]],
    'event_kind': NotRequired[Literal['gp', 'test']],
}, total=False)

MotogpLatestSessionStreamParams = TypedDict('MotogpLatestSessionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_legacy_id': NotRequired[Literal[-1, 1, 2, 3, 5, 7, 8, 9, 10, 19]],
    'event_kind': NotRequired[Literal['gp', 'test']],
}, total=False)

MotogpNextLiveSessionDefaultParams = TypedDict('MotogpNextLiveSessionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MotogpNextLiveSessionTextResponseParams = TypedDict('MotogpNextLiveSessionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MotogpNextLiveSessionStreamParams = TypedDict('MotogpNextLiveSessionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MotogpEntryListDefaultParams = TypedDict('MotogpEntryListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEntryListTextResponseParams = TypedDict('MotogpEntryListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEntryListStreamParams = TypedDict('MotogpEntryListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEntryGridOptionsDefaultParams = TypedDict('MotogpEntryGridOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MotogpEntryGridOptionsTextResponseParams = TypedDict('MotogpEntryGridOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MotogpEntryGridOptionsStreamParams = TypedDict('MotogpEntryGridOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MotogpEventFilesDefaultParams = TypedDict('MotogpEventFilesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEventFilesTextResponseParams = TypedDict('MotogpEventFilesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEventFilesStreamParams = TypedDict('MotogpEventFilesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpEventsDefaultParams = TypedDict('MotogpEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_uuid': Required[str],
    'is_finished': NotRequired[bool],
}, total=False)

MotogpEventsTextResponseParams = TypedDict('MotogpEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_uuid': Required[str],
    'is_finished': NotRequired[bool],
}, total=False)

MotogpEventsStreamParams = TypedDict('MotogpEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_uuid': Required[str],
    'is_finished': NotRequired[bool],
}, total=False)

MotogpRidersDefaultParams = TypedDict('MotogpRidersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category_uuid': NotRequired[str],
}, total=False)

MotogpRidersTextResponseParams = TypedDict('MotogpRidersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category_uuid': NotRequired[str],
}, total=False)

MotogpRidersStreamParams = TypedDict('MotogpRidersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category_uuid': NotRequired[str],
}, total=False)

MotogpRiderDefaultParams = TypedDict('MotogpRiderDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MotogpRiderTextResponseParams = TypedDict('MotogpRiderTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MotogpRiderStreamParams = TypedDict('MotogpRiderStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MotogpRiderStatisticsDefaultParams = TypedDict('MotogpRiderStatisticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

MotogpRiderStatisticsTextResponseParams = TypedDict('MotogpRiderStatisticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

MotogpRiderStatisticsStreamParams = TypedDict('MotogpRiderStatisticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

MotogpRiderStatsDefaultParams = TypedDict('MotogpRiderStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

MotogpRiderStatsTextResponseParams = TypedDict('MotogpRiderStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

MotogpRiderStatsStreamParams = TypedDict('MotogpRiderStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

MotogpSeasonsDefaultParams = TypedDict('MotogpSeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

MotogpSeasonsTextResponseParams = TypedDict('MotogpSeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

MotogpSeasonsStreamParams = TypedDict('MotogpSeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

MotogpSessionsDefaultParams = TypedDict('MotogpSessionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpSessionsTextResponseParams = TypedDict('MotogpSessionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpSessionsStreamParams = TypedDict('MotogpSessionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStandingsFilesDefaultParams = TypedDict('MotogpStandingsFilesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStandingsFilesTextResponseParams = TypedDict('MotogpStandingsFilesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStandingsFilesStreamParams = TypedDict('MotogpStandingsFilesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpStartingGridDefaultParams = TypedDict('MotogpStartingGridDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_year': Required[int],
    'shortname': Required[str],
    'category_name': Required[str],
}, total=False)

MotogpStartingGridTextResponseParams = TypedDict('MotogpStartingGridTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_year': Required[int],
    'shortname': Required[str],
    'category_name': Required[str],
}, total=False)

MotogpStartingGridStreamParams = TypedDict('MotogpStartingGridStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_year': Required[int],
    'shortname': Required[str],
    'category_name': Required[str],
}, total=False)

MotogpTeamsDefaultParams = TypedDict('MotogpTeamsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season_year': Required[int],
    'category_uuid': Required[str],
}, total=False)

MotogpTeamsTextResponseParams = TypedDict('MotogpTeamsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season_year': Required[int],
    'category_uuid': Required[str],
}, total=False)

MotogpTeamsStreamParams = TypedDict('MotogpTeamsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season_year': Required[int],
    'category_uuid': Required[str],
}, total=False)

MotogpTeamDefaultParams = TypedDict('MotogpTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

MotogpTeamTextResponseParams = TypedDict('MotogpTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

MotogpTeamStreamParams = TypedDict('MotogpTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

MotogpWorldStandingsDefaultParams = TypedDict('MotogpWorldStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['team', 'constructor', 'rider']],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpWorldStandingsTextResponseParams = TypedDict('MotogpWorldStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['team', 'constructor', 'rider']],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)

MotogpWorldStandingsStreamParams = TypedDict('MotogpWorldStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['team', 'constructor', 'rider']],
    'season_uuid': Required[str],
    'category_uuid': Required[str],
}, total=False)
