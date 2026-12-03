# Etap 1: budowanie paczki .whl
FROM python:3.12-slim AS builder
WORKDIR /build
RUN pip install --no-cache-dir build setuptools
COPY pyproject.toml ./
COPY src ./src
RUN python -m build --wheel --outdir /wheels

# Etap 2: czysty obraz uruchomieniowy
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /wheels/*.whl /wheels/
RUN pip install --no-cache-dir /wheels/*.whl && rm -rf /wheels
ENTRYPOINT ["py-walidator"]