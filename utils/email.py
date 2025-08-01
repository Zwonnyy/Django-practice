from django.core.mail import send_mail


def send_email(subject, message, from_email, to_email):
    if isinstance(to_email, str):  # 문자열 하나면 리스트로 감싸기
        to_email = [to_email]
    send_mail(subject, message, from_email, to_email)