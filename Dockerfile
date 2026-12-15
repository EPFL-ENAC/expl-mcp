FROM python:3.13.18-alpine3.23

COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /uvx /bin/

WORKDIR /app

COPY uv.lock pyproject.toml /app/
COPY start.sh /app/
COPY expl_mcp /app/expl_mcp

RUN apk upgrade --no-cache \
	# pip is not needed at runtime and vendors outdated packages that Trivy flags
	&& rm -rf /usr/local/lib/python3.13/site-packages/pip* /usr/local/bin/pip* \
	&& uv pip install --system --no-cache-dir -e /app

ENTRYPOINT ["sh", "start.sh"]
