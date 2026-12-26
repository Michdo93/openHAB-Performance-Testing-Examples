FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends iputils-ping \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir openhab-performance-monitor
WORKDIR /app
CMD ["ohperf", "monitor"]
