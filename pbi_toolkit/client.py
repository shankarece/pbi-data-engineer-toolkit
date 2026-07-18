"""Power BI API Client."""

import json
import logging
from typing import Dict, Any, Optional, List

import requests
from azure.identity import ClientSecretCredential

logger = logging.getLogger(__name__)


class PowerBIClient:
    """Client for Power BI REST API operations."""

    BASE_URL = "https://api.powerbi.com/v1.0/myorg"

    def __init__(
        self,
        workspace_id: str,
        service_principal_id: str = None,
        service_principal_secret: str = None,
        tenant_id: str = None,
        access_token: str = None,
    ):
        """Initialize Power BI Client.

        Args:
            workspace_id: Power BI workspace ID
            service_principal_id: Azure Service Principal ID
            service_principal_secret: Service Principal secret
            tenant_id: Azure Tenant ID
            access_token: Direct access token (alternative to SP auth)
        """
        self.workspace_id = workspace_id
        self.base_url = f"{self.BASE_URL}/groups/{workspace_id}"

        if access_token:
            self.access_token = access_token
        elif service_principal_id and service_principal_secret and tenant_id:
            self.access_token = self._get_token(
                service_principal_id,
                service_principal_secret,
                tenant_id
            )
        else:
            raise ValueError(
                "Either provide access_token or service principal credentials"
            )

        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    @staticmethod
    def _get_token(
        client_id: str,
        client_secret: str,
        tenant_id: str
    ) -> str:
        """Get access token using service principal."""
        credential = ClientSecretCredential(
            tenant_id=tenant_id,
            client_id=client_id,
            client_secret=client_secret
        )
        token = credential.get_token("https://analysis.windows.net/.default")
        return token.token

    def get_datasets(self) -> List[Dict[str, Any]]:
        """Get all datasets in workspace.

        Returns:
            List of dataset information
        """
        response = requests.get(
            f"{self.base_url}/datasets",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json().get("value", [])

    def get_reports(self) -> List[Dict[str, Any]]:
        """Get all reports in workspace.

        Returns:
            List of report information
        """
        response = requests.get(
            f"{self.base_url}/reports",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json().get("value", [])

    def trigger_refresh(self, dataset_id: str) -> bool:
        """Trigger dataset refresh.

        Args:
            dataset_id: ID of dataset to refresh

        Returns:
            Success status
        """
        response = requests.post(
            f"{self.base_url}/datasets/{dataset_id}/refreshes",
            headers=self.headers
        )
        response.raise_for_status()
        logger.info(f"Refresh triggered for dataset {dataset_id}")
        return True

    def get_refresh_schedule(self, dataset_id: str) -> Dict[str, Any]:
        """Get refresh schedule for dataset.

        Args:
            dataset_id: Dataset ID

        Returns:
            Refresh schedule configuration
        """
        response = requests.get(
            f"{self.base_url}/datasets/{dataset_id}/refreshSchedules",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()

    def set_refresh_schedule(
        self,
        dataset_id: str,
        schedule: Dict[str, Any]
    ) -> bool:
        """Set refresh schedule for dataset.

        Args:
            dataset_id: Dataset ID
            schedule: Schedule configuration

        Returns:
            Success status
        """
        response = requests.patch(
            f"{self.base_url}/datasets/{dataset_id}/refreshSchedules",
            headers=self.headers,
            json=schedule
        )
        response.raise_for_status()
        logger.info(f"Refresh schedule set for dataset {dataset_id}")
        return True

    def deploy_model(self, model: Any, workspace_id: str = None) -> str:
        """Deploy a semantic model to Power BI.

        Args:
            model: SemanticModel instance
            workspace_id: Target workspace (defaults to init workspace)

        Returns:
            Deployed dataset ID
        """
        workspace_id = workspace_id or self.workspace_id
        model_json = model.to_json()

        response = requests.post(
            f"{self.base_url}/datasets",
            headers=self.headers,
            json=json.loads(model_json)
        )
        response.raise_for_status()
        dataset_id = response.json().get("id")
        logger.info(f"Model deployed with ID {dataset_id}")
        return dataset_id

    def get_dataset_metadata(self, dataset_id: str) -> Dict[str, Any]:
        """Get metadata for a dataset.

        Args:
            dataset_id: Dataset ID

        Returns:
            Dataset metadata
        """
        response = requests.get(
            f"{self.base_url}/datasets/{dataset_id}",
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()

    def clone_report(
        self,
        report_id: str,
        new_name: str,
        target_workspace_id: str = None
    ) -> str:
        """Clone a report to another workspace.

        Args:
            report_id: Source report ID
            new_name: Name for cloned report
            target_workspace_id: Target workspace

        Returns:
            New report ID
        """
        target_workspace_id = target_workspace_id or self.workspace_id
        payload = {
            "name": new_name,
            "targetWorkspaceId": target_workspace_id,
        }

        response = requests.post(
            f"{self.base_url}/reports/{report_id}/Clone",
            headers=self.headers,
            json=payload
        )
        response.raise_for_status()
        return response.json().get("id")
