from googleapiclient.discovery import build


def build_gmail_service(credentials):
    return build(
        "gmail",
        "v1",
        credentials=credentials
    )