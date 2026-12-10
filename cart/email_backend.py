from django.core.mail.backends.base import BaseEmailBackend


class ReadableConsoleBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        for message in email_messages:
            print('\n========== ПИСЬМО ==========')
            print('Кому:', ', '.join(message.to))
            print('Тема:', message.subject)
            print()
            print(message.body)
            print('============================\n')
        return len(email_messages)
