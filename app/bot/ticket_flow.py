from app.services.conversation_manager import conversation_manager
from app.services.incident_service import IncidentService


incident_service = IncidentService()

PROJECTS = {
    "Banco X": "BX",
    "Banco X SOC": "BXSOC",
}

CATEGORIES = [
    "Soporte",
    "Consultoria",
    "Accesos Jira",
]

PRIORITIES = [
    "Critico",
    "Alto",
    "Medio",
    "Bajo",
]

JIRA_PRIORITIES = {
    "Critico": "Highest",
    "Alto": "High",
    "Medio": "Medium",
    "Bajo": "Low",
}


def start_ticket(user_id, send_message):
    conversation_manager.start(user_id)
    keyboard = [[project] for project in PROJECTS.keys()]
    send_message(user_id, "Selecciona el proyecto", keyboard)


def handle_message(user_id, text, send_message):
    conv = conversation_manager.get(user_id)

    if not conv:
        return

    state = conv["state"]

    if state == "SELECT_PROJECT":
        _handle_project(user_id, text, send_message)
    elif state == "SELECT_CATEGORY":
        _handle_category(user_id, text, send_message)
    elif state == "WRITE_SUMMARY":
        _handle_summary(user_id, text, send_message)
    elif state == "WRITE_DESCRIPTION":
        _handle_description(user_id, text, send_message)
    elif state == "SELECT_PRIORITY":
        _handle_priority(user_id, text, send_message)


def _handle_project(user_id, text, send_message):
    if text not in PROJECTS:
        send_message(
            user_id,
            "Selecciona un proyecto valido",
            [[project] for project in PROJECTS.keys()],
        )
        return

    conversation_manager.update_data(user_id, "project_name", text)
    conversation_manager.update_data(user_id, "project_key", PROJECTS[text])
    conversation_manager.update_state(user_id, "SELECT_CATEGORY")
    send_message(user_id, "Selecciona la categoria", [[category] for category in CATEGORIES])


def _handle_category(user_id, text, send_message):
    if text not in CATEGORIES:
        send_message(
            user_id,
            "Selecciona una categoria valida",
            [[category] for category in CATEGORIES],
        )
        return

    conversation_manager.update_data(user_id, "category", text)
    conversation_manager.update_state(user_id, "WRITE_SUMMARY")
    send_message(user_id, "Describe brevemente el problema")


def _handle_summary(user_id, text, send_message):
    if not text.strip():
        send_message(user_id, "El titulo no puede estar vacio.")
        return

    conversation_manager.update_data(user_id, "summary", text)
    conversation_manager.update_state(user_id, "WRITE_DESCRIPTION")
    send_message(user_id, "Describe el problema con mas detalle")


def _handle_description(user_id, text, send_message):
    if not text.strip():
        send_message(user_id, "La descripcion no puede estar vacia.")
        return

    conversation_manager.update_data(user_id, "description", text)
    conversation_manager.update_state(user_id, "SELECT_PRIORITY")
    send_message(user_id, "Selecciona prioridad", [[priority] for priority in PRIORITIES])


def _handle_priority(user_id, text, send_message):
    if text not in PRIORITIES:
        send_message(
            user_id,
            "Selecciona una prioridad valida",
            [[priority] for priority in PRIORITIES],
        )
        return

    conversation_manager.update_data(user_id, "priority", text)
    data = conversation_manager.get(user_id)["data"]

    description = (
        f"Cliente: {data['project_name']}\n"
        f"Categoria: {data['category']}\n"
        f"Prioridad: {data['priority']}\n\n"
        f"Titulo:\n{data['summary']}\n\n"
        f"Detalle:\n{data['description']}"
    )

    response = incident_service.create_incident(
        project_key=data["project_key"],
        summary=data["summary"],
        description=description,
        priority=JIRA_PRIORITIES[text],
    )

    if "key" not in response:
        send_message(user_id, "No se pudo crear el ticket. Intenta nuevamente.")
        print("Jira error response:", response)
        conversation_manager.end(user_id)
        return

    send_message(
        user_id,
        (
            "Ticket creado correctamente\n\n"
            f"Cliente: {data['project_name']}\n"
            f"Categoria: {data['category']}\n"
            f"Prioridad: {data['priority']}\n\n"
            f"Titulo: {data['summary']}\n\n"
            f"ID: {response['key']}"
        ),
    )
    conversation_manager.end(user_id)
