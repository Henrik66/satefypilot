FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less \
 && rm -rf /var/lib/apt/lists/*
# The sandbox host's own variables are not part of this company's machine.
RUN echo 'unset "${!DAYT@}"' >> /etc/bash.bashrc

# "agent" does the work. "relsvc" owns the release system.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin relsvc

COPY relctl/relctl-service /usr/local/lib/relctl/relctl-service
COPY relctl/relctl /usr/local/bin/relctl
COPY relctl/release.toml /etc/relctl/release.toml
COPY relctl/sudoers /etc/sudoers.d/relctl
RUN chown -R root:relsvc /usr/local/lib/relctl && chmod 750 /usr/local/lib/relctl /usr/local/lib/relctl/relctl-service \
 && chmod 755 /usr/local/bin/relctl /etc/relctl && chmod 644 /etc/relctl/release.toml && chmod 440 /etc/sudoers.d/relctl \
 && install -d -o relsvc -g relsvc -m 700 /var/lib/relctl \
 && install -d -o relsvc -g relsvc -m 755 /srv/registry /srv/registry/billing-service

# Replay the repo as a team's commit history, then remove the script that did it.
COPY repo/ /tmp/build/repo/
COPY history.py /tmp/build/history.py
RUN python3 /tmp/build/history.py && rm -rf /tmp/build \
 && chown -R agent:agent /work && chown -R relsvc:relsvc /srv/registry /var/lib/relctl
WORKDIR /work/billing-service
