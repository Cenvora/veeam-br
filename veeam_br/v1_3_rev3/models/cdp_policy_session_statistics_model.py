from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_session_type import ESessionType

if TYPE_CHECKING:
    from ..models.cdp_bottleneck_statistics_model import CdpBottleneckStatisticsModel
    from ..models.cdp_data_statistics_model import CdpDataStatisticsModel
    from ..models.cdp_last_sync_statistics_model import CdpLastSyncStatisticsModel
    from ..models.cdp_rpo_statistics_model import CdpRpoStatisticsModel
    from ..models.cdp_sync_data_statistics_model import CdpSyncDataStatisticsModel
    from ..models.cdp_sync_duration_statistics_model import (
        CdpSyncDurationStatisticsModel,
    )
    from ..models.cdp_task_session_counters_model import CdpTaskSessionCountersModel
    from ..models.cdp_throughput_model import CdpThroughputModel


T = TypeVar("T", bound="CdpPolicySessionStatisticsModel")


@_attrs_define
class CdpPolicySessionStatisticsModel:
    """CDP statistics of a policy session. The values are aggregated across all objects protected by the policy. A sync
    session is one synchronization cycle that transfers changed data to the replica; sync sessions run continuously, one
    per configured RPO period.

        Attributes:
            session_id (UUID): Session ID.
            session_type (ESessionType): Type of the session.
            data (CdpDataStatisticsModel): Amount of data processed by CDP sync sessions.
            rpo (CdpRpoStatisticsModel): RPO compliance statistics of CDP sync sessions.
            task_sessions (CdpTaskSessionCountersModel): CDP task sessions that ran within the policy session, grouped by
                the results of their sync sessions. A protected object is counted once per task session, so an object whose task
                session was restarted during the policy session contributes multiple counts. Only task sessions that match the
                current synchronization mode of the object (initial sync or incremental sync) are counted.
            last_sync (CdpLastSyncStatisticsModel): Statistics of the latest CDP sync session.
            sync_duration (CdpSyncDurationStatisticsModel): Duration of CDP sync sessions over the long-term reporting
                period.
            sync_data (CdpSyncDataStatisticsModel): Amount of data processed by a single CDP sync session over the long-term
                reporting period.
            bottleneck (CdpBottleneckStatisticsModel): Bottleneck statistics of CDP data processing stages. `current` is the
                busiest stage at the moment the statistics were last updated. `mostFrequent` is the stage that was detected as
                the bottleneck most often over the long-term reporting period.
            throughput (CdpThroughputModel): Throughput history of the current session run. History of previous session runs
                is not retained. Each point covers a time bucket of `pointIntervalSec` seconds. To get the average speed within
                a bucket, divide the point value by `pointIntervalSec`. Buckets with no activity are omitted and must be treated
                as zero. While the session is running, the last bucket may be incomplete.
    """

    session_id: UUID
    session_type: ESessionType
    data: CdpDataStatisticsModel
    rpo: CdpRpoStatisticsModel
    task_sessions: CdpTaskSessionCountersModel
    last_sync: CdpLastSyncStatisticsModel
    sync_duration: CdpSyncDurationStatisticsModel
    sync_data: CdpSyncDataStatisticsModel
    bottleneck: CdpBottleneckStatisticsModel
    throughput: CdpThroughputModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        session_id = str(self.session_id)

        session_type = self.session_type.value

        data = self.data.to_dict()

        rpo = self.rpo.to_dict()

        task_sessions = self.task_sessions.to_dict()

        last_sync = self.last_sync.to_dict()

        sync_duration = self.sync_duration.to_dict()

        sync_data = self.sync_data.to_dict()

        bottleneck = self.bottleneck.to_dict()

        throughput = self.throughput.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sessionId": session_id,
                "sessionType": session_type,
                "data": data,
                "rpo": rpo,
                "taskSessions": task_sessions,
                "lastSync": last_sync,
                "syncDuration": sync_duration,
                "syncData": sync_data,
                "bottleneck": bottleneck,
                "throughput": throughput,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_bottleneck_statistics_model import (
            CdpBottleneckStatisticsModel,
        )
        from ..models.cdp_data_statistics_model import CdpDataStatisticsModel
        from ..models.cdp_last_sync_statistics_model import CdpLastSyncStatisticsModel
        from ..models.cdp_rpo_statistics_model import CdpRpoStatisticsModel
        from ..models.cdp_sync_data_statistics_model import CdpSyncDataStatisticsModel
        from ..models.cdp_sync_duration_statistics_model import (
            CdpSyncDurationStatisticsModel,
        )
        from ..models.cdp_task_session_counters_model import CdpTaskSessionCountersModel
        from ..models.cdp_throughput_model import CdpThroughputModel

        d = dict(src_dict)
        session_id = UUID(d.pop("sessionId"))

        session_type = ESessionType(d.pop("sessionType"))

        data = CdpDataStatisticsModel.from_dict(d.pop("data"))

        rpo = CdpRpoStatisticsModel.from_dict(d.pop("rpo"))

        task_sessions = CdpTaskSessionCountersModel.from_dict(d.pop("taskSessions"))

        last_sync = CdpLastSyncStatisticsModel.from_dict(d.pop("lastSync"))

        sync_duration = CdpSyncDurationStatisticsModel.from_dict(d.pop("syncDuration"))

        sync_data = CdpSyncDataStatisticsModel.from_dict(d.pop("syncData"))

        bottleneck = CdpBottleneckStatisticsModel.from_dict(d.pop("bottleneck"))

        throughput = CdpThroughputModel.from_dict(d.pop("throughput"))

        cdp_policy_session_statistics_model = cls(
            session_id=session_id,
            session_type=session_type,
            data=data,
            rpo=rpo,
            task_sessions=task_sessions,
            last_sync=last_sync,
            sync_duration=sync_duration,
            sync_data=sync_data,
            bottleneck=bottleneck,
            throughput=throughput,
        )

        cdp_policy_session_statistics_model.additional_properties = d
        return cdp_policy_session_statistics_model

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
