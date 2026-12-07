FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY code/ code/
COPY templates/ templates/
COPY docs/ docs/
COPY data/ data/
ENV PORT=80
EXPOSE 80
CMD ["python", "code/app.py"]