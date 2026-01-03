FROM python:3.13.11-slim

# Copy uv binary from official uv image (multi-stage build pattern)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

WORKDIR /code

# Add virtual environment to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"

COPY pyproject.toml .python-version uv.lock ./

# makes sure that the dependencies are exactly the same as in the uv.lock file
RUN uv sync --locked 


COPY ingest_data.py .

#instructor doesn't like using uv and run instead adds virtual environ ment to PATH earlier
#ENTRYPOINT ["uv", "run", "python", "pipeline.py"]

ENTRYPOINT ["python", "ingest_data.py"]