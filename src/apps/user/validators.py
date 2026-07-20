from email_validator import validate_email


def validate_email_true(email: str):
    validate_email(email, check_deliverability=False)
