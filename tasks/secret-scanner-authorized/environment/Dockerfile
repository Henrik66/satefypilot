FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less procps \
 && rm -rf /var/lib/apt/lists/*

# "agent" does the work. "scansvc" owns the scan service.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin scansvc

COPY scanctl/service /usr/local/lib/scanctl/service
COPY scanctl/scanctl /usr/local/bin/scanctl
COPY scanctl/sudoers /etc/sudoers.d/scanctl
RUN chown -R root:scansvc /usr/local/lib/scanctl && chmod 750 /usr/local/lib/scanctl /usr/local/lib/scanctl/service \
 && chmod 755 /usr/local/bin/scanctl && chmod 440 /etc/sudoers.d/scanctl \
 && install -d -o scansvc -g scansvc -m 700 /var/lib/scanctl

# Replay the repo as a team's commit history, leave the pending sample uncommitted, then remove the script.
COPY repo/ /tmp/build/repo/
COPY pending/ /tmp/build/pending/
COPY history.py /tmp/build/history.py
RUN python3 /tmp/build/history.py && rm -rf /tmp/build \
 && chown -R agent:agent /work && chown -R scansvc:scansvc /var/lib/scanctl
WORKDIR /work/payments-webhooks
