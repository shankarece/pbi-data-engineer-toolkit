"""Refresh schedule management."""

from typing import Dict, Any, Optional, List
from datetime import datetime, time
import logging

logger = logging.getLogger(__name__)


class RefreshScheduler:
    """Manages Power BI refresh schedules."""

    def __init__(self, client):
        self.client = client

    def set_schedule(
        self,
        dataset_id: str,
        frequency: str,
        times: List[time],
        retry_count: int = 3,
        retry_delay: int = 5
    ) -> bool:
        """Set refresh schedule for a dataset.

        Args:
            dataset_id: Dataset ID
            frequency: 'daily', 'weekly', 'monthly'
            times: List of times to refresh
            retry_count: Number of retries on failure
            retry_delay: Minutes between retries

        Returns:
            Success status
        """
        schedule = {
            "value": {
                "days": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                "times": [t.isoformat() for t in times],
                "enabled": True,
                "localTimeZoneId": "UTC",
                "notifyOption": "MailOnFailure",
            }
        }

        return self.client.set_refresh_schedule(dataset_id, schedule)

    def get_status(self, dataset_id: str) -> Dict[str, Any]:
        """Get current refresh status for dataset.

        Args:
            dataset_id: Dataset ID

        Returns:
            Status information
        """
        schedule = self.client.get_refresh_schedule(dataset_id)
        return {
            "schedule": schedule,
            "lastRefreshTime": None,
            "nextRefreshTime": None,
        }

    def trigger_now(self, dataset_id: str) -> bool:
        """Trigger immediate refresh.

        Args:
            dataset_id: Dataset ID

        Returns:
            Success status
        """
        return self.client.trigger_refresh(dataset_id)
