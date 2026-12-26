FROM python:3.12-slim

# Create a normal user: the agent must not run as root
RUN useradd --create-home agent

WORKDIR /app
COPY agent.py .

# Tracing library (installed as root, before switching to the normal user)
RUN pip install --no-cache-dir opentelemetry-sdk==1.45.3 azure-monitor-opentelemetry-exporter==1.0.0b61

USER agent
ENTRYPOINT ["python", "agent.py"]
