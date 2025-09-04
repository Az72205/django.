from django.shortcuts import render, redirect
import requests
from .forms import FeedBack

TELEGRAM_BOT_TOKEN = '8024602179:AAFDVhaPQTO27VadZ4Q-r84xW_ePXzXE0B4'
TELEGRAM_CHAT_ID = '5783542402'

def send_telegram_message(text):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    data = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': text,
        'parse_mode': 'HTML'
    }
    requests.post(url, data=data)

def feedback_view(request):
    if request.method == 'POST':
        form = FeedBack(request.POST)
        if form.is_valid():
            feedback = form.save()

            message = f'<b>New Feedback Received</b>\n\nName: {feedback.name}\nPhone: {feedback.phone}\nMessage: {feedback.message}'
            send_telegram_message(message)

            return redirect('success')
    else:
        form = FeedBack()
    return render(request, 'feedback_form.html', {'form': form})