
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

# Copy downloaded Python packages
COPY wheelhouse/ /wheelhouse/

# Install dependencies without accessing PyPI
RUN python -m pip install \
    --no-cache-dir \
    --no-index \
    --find-links=/wheelhouse \
    -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
