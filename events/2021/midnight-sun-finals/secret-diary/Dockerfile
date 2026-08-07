FROM python:alpine

COPY src/ /
RUN pip3 install -r requirements.txt

EXPOSE 5000
ENV FLASK_APP app.py

CMD [ "gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app" ]
