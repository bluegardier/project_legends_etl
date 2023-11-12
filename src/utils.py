from datetime import datetime


def date_unix_converter(datetime_str: str) -> str:
    """
    Converts datetime to Unix Datetime.

    Args:
        datetime_str (str): Datetime in format YYYY-MM-DD HH:MM:SS

    Returns:
        str: Unix Datetime
    """
    formatted_datetime = datetime.strptime(
        datetime_str,
        "%Y-%m-%d %H:%M:%S"
        )
    unix_timestamp = str(int(formatted_datetime.timestamp()))

    return unix_timestamp
