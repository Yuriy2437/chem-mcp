FROM public.ecr.aws/docker/library/python:3.12-slim
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 /lambda-adapter /opt/extensions/lambda-adapter
ENV PORT=8080 HOST=0.0.0.0 MCP_TRANSPORT=streamable-http PYTHONUNBUFFERED=1
WORKDIR /var/task
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir .
CMD ["python", "-m", "chem_mcp.server"]
