from app.integrations.jira import JiraService


class IncidentService:
    def __init__(self):
        self.jira_service = JiraService()

    def create_incident(
        self,
        project_key: str,
        summary: str,
        description: str,
        priority: str = "Medium",
        issue_type: str = None,
        request_type: str = None,
    ):
        return self.jira_service.create_ticket(
            project_key=project_key,
            summary=summary,
            description=description,
            priority=priority,
            issue_type=issue_type,
            request_type=request_type,
        )
