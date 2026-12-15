# Use the official uv image with Python 3.12
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

# Set the working directory inside the container
WORKDIR /app

# Copy dependency definitions first
COPY pyproject.toml uv.lock ./

# Install production dependencies without building/installing the local project yet
RUN uv sync --frozen --no-dev --no-install-project
COPY README.md ./
# Copy application source code
COPY src/ ./src/
# Copy CSV datasets served by the GET endpoints
COPY datasets/ ./datasets/

# Install the project package now that src/ is present
RUN uv sync --frozen --no-dev

# Expose the application port
EXPOSE 8000

# Start the FastAPI application
CMD ["uv", "run", "--no-sync", "uvicorn", "bank_transaction_api.main:app", "--host", "0.0.0.0", "--port", "8000"]