FROM python:3.12-slim

# Create a normal user: the agent must not run as root
RUN useradd --create-home agent

WORKDIR /app
COPY agent.py .

USER agent
ENTRYPOINT ["python", "agent.py"]
