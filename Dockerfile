FROM python:3.12-slim
WORKDIR /app
COPY agentgenesis.py factory.py server.py ./
COPY api ./api
COPY public ./public
RUN useradd --create-home agent
USER agent
ENV AGENTGENESIS_BIND=0.0.0.0 PORT=8000 PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "server.py"]
