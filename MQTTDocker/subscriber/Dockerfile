FROM python:3.10-slim
WORKDIR /app
RUN pip install paho-mqtt
COPY subscriber.py .
CMD ["python", "subscriber.py"]