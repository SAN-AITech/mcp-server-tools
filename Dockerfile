# Multi-stage Dockerfile for MCP Server Tools

# ===========================================
# Build Stage
# ===========================================
FROM python:3.12-slim as builder

# Install build dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Set working directory
WORKDIR /app

# Copy dependency files and README for hatchling
COPY pyproject.toml README.md ./

# Install dependencies
RUN uv sync --prod

# ===========================================
# Production Stage
# ===========================================
FROM python:3.12-slim as production

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Set working directory
WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Copy application code
COPY main.py .
COPY src/ ./src/

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expose port
EXPOSE 8050

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8050/health || exit 1

# Run the server
CMD ["uv", "run", "python", "main.py"]

# ===========================================
# Development Stage
# ===========================================
FROM python:3.12-slim as development

# Install development dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Set working directory
WORKDIR /app

# Copy dependency files and README for hatchling
COPY pyproject.toml README.md ./

# Install dependencies including dev tools
RUN uv sync --dev

# Copy application code
COPY main.py .
COPY src/ ./src/

# Create non-root user
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expose port
EXPOSE 8050

# Run development server with auto-reload
CMD ["uv", "run", "python", "main.py", "--dev"] 