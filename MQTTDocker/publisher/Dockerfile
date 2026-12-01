FROM python:3.10-slim
WORKDIR /app
RUN pip install paho-mqtt
COPY publisher.py .
CMD ["python", "publisher.py"]