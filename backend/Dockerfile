FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY pyproject.toml .
COPY src/ src/
RUN pip install --no-cache-dir --no-deps .
EXPOSE 8000
CMD [ "uvicorn", "rugby_analysis.main:app", "--host", "0.0.0.0", "--port", "8000" ]