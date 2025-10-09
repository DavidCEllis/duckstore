# 3.13 base image
FROM astral/uv:python3.13-bookworm

# Create a non-privileged user that the app will run under.
# See https://docs.docker.com/go/dockerfile-user-best-practices/
ARG UID=10001
RUN adduser \
    --disabled-password \
    --gecos "" \
    --home "/home/appuser" \
    --shell "/sbin/nologin" \
    --uid "${UID}" \
    appuser

USER appuser

# Keeps Python from buffering stdout and stderr to avoid situations where
# the application crashes without emitting any logs due to buffering.
ENV PYTHONUNBUFFERED=1

# Compile bytecode for UV
# Exclude the dev dependencies as this is for deployment
ENV UV_COMPILE_BYTECODE=1
ENV UV_NO_DEV=1

WORKDIR /duckstore
COPY . .
RUN uv sync --locked

EXPOSE 8080/tcp

CMD ["uv", "run", "duckstore", "--folder=/storedata"]
