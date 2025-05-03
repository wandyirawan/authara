# ---- Builder Stage ----
FROM python:3.12-slim-bookworm as builder

# Install required tools
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Install UV
ENV UV_NO_MODIFY_PATH=1
RUN curl -LsSf https://astral.sh/uv/install.sh | sh

# Setup working dir
WORKDIR /app

# Copy only requirement-related files first (to leverage cache)
COPY pyproject.toml uv.lock ./

# Create virtual environment and sync deps
RUN ~/.local/bin/uv venv /venv && \
    . /venv/bin/activate && \
    ~/.local/bin/uv sync --locked && \
    find /venv -type d -name '__pycache__' -exec rm -rf {} +

# ---- Final Minimal Runtime Stage ----
FROM python:3.12-slim-bookworm

# Copy virtual env only
COPY --from=builder /venv /venv

# Set env to use venv
ENV PATH="/venv/bin:$PATH"

# Setup app
WORKDIR /app
COPY . .

# Expose and run
EXPOSE 8000
CMD ["granian", "--interface", "asgi", "--app", "authserver.asgi:application", "--host", "0.0.0.0", "--port", "8000"]

