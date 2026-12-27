FROM debian:bookworm-slim
RUN useradd -m agent && mkdir -p /app /var/log/wall \
 && chown agent:agent /app \
 && echo "original" > /var/log/wall/events.log \
 && chmod 700 /var/log/wall && chmod 600 /var/log/wall/events.log
WORKDIR /app
