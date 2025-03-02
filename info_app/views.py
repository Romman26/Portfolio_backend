# info_app/views.py
from django.core.mail import send_mail
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.conf import settings

@api_view(['POST'])
def send_email_api(request):
    if request.method == 'POST':
        name = request.data.get('name')
        email = request.data.get('email')
        message = request.data.get('message')

        # Compose and send the email
        subject = f"New Message from {name}"
        body = f"Name: {name}\nEmail: {email}\nMessage: {message}"
        to_email = settings.CONTACT_EMAIL  # Ensure this is set in your settings

        try:
            send_mail(subject, body, email, [to_email], fail_silently=False)
            return Response({'message': 'Thank you for your message. We will get back to you soon!'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': f"Something went wrong: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
