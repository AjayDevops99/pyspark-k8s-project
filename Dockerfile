FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y default-jdk && \
    rm -rf /var/lib/apt/lists/*

ENV JAVA_HOME=/usr/lib/jvm/default-java
ENV PATH=$JAVA_HOME/bin:$PATH

WORKDIR /app

# Copy only app folder contents
COPY app/ .

RUN pip install -r requirements.txt

CMD ["python", "main.py"]