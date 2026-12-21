FROM python:3.14.8-slim
WORKDIR /opt/basil
COPY docker/entrypoint.sh /usr/local/bin/basil-smoke
COPY scripts/run_integrity.py .
COPY src/integrity/ src/integrity/
RUN chmod 0555 /usr/local/bin/basil-smoke && mkdir -p /basil/synthetic
USER 10001:10001
ENTRYPOINT ["/usr/local/bin/basil-smoke"]
