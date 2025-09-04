from celery import Celery

app = Celery(__name__)

app.conf.broker_url = 'redis://redis:6379/0'
app.conf.result_backend = 'redis://redis:6379/0'

# Import modules containing Celery tasks so they get registered
import telegram
