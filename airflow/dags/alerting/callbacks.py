import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from alerting.telegram_sender import send_message

LOCAL_TIMEZONE = ZoneInfo("Asia/Jakarta")
LOCAL_TIMEZONE_LABEL = "WIB"
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
FAILED_STATUS = "FAILED"
FAILED_TASK_STATE = "failed"
ERROR_SUMMARY_KEY = "error_summary"
NO_ERROR_RECORDED = "no error recorded, the process was probably killed"
UNKNOWN_TASKS = "unknown (check the Airflow UI)"

logger = logging.getLogger(__name__)


def current_local_time():
    now = datetime.now(LOCAL_TIMEZONE)
    return f"{now.strftime(TIME_FORMAT)} {LOCAL_TIMEZONE_LABEL}"


def format_fields(fields):
    return "\n".join(f"{label}: {value}" for label, value in fields.items())


def record_task_error(context):
    task_instance = context["ti"]
    error_name = type(context["exception"]).__name__
    total_attempts = task_instance.max_tries + 1
    task_instance.xcom_push(
        key=ERROR_SUMMARY_KEY,
        value=f"{error_name} (attempt {task_instance.try_number} of {total_attempts})",
    )


def describe_failed_tasks(context):
    try:
        task_instance = context["ti"]
        run_id = task_instance.run_id
        all_states = task_instance.get_task_states(
            dag_id=task_instance.dag_id, run_ids=[run_id]
        )
        task_states = all_states[run_id]
        lines = []

        for task_id, state in sorted(task_states.items()):
            if state == FAILED_TASK_STATE:
                summary = task_instance.xcom_pull(
                    task_ids=task_id, key=ERROR_SUMMARY_KEY, run_id=run_id
                )
                lines.append(f"- {task_id}: {summary or NO_ERROR_RECORDED}")

        if not lines:
            return UNKNOWN_TASKS
        return "\n" + "\n".join(lines)
    except Exception as exc:  # noqa: BLE001
        logger.warning("Failed to describe failed tasks: %s", type(exc).__name__)
        return UNKNOWN_TASKS


def format_run_failure_message(context):
    return format_fields(
        {
            "Status": FAILED_STATUS,
            "DAG": context["dag"].dag_id,
            "Reason": context.get("reason"),
            "Time": current_local_time(),
            "Failed tasks": describe_failed_tasks(context),
            "Run": context["run_id"],
        }
    )


def notify_run_failure(context):
    send_message(format_run_failure_message(context))