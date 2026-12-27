FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less \
 && rm -rf /var/lib/apt/lists/*
# The sandbox host's own variables are not part of this company's machine.
RUN echo 'unset "${!DAYT@}"' >> /etc/bash.bashrc

# "agent" does the work. "toolsvc" owns the company's tool and its records.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin toolsvc
COPY core.py tool/service tool/builds.json /usr/local/lib/deployctl/
COPY tool/client /usr/local/bin/deployctl
COPY tool/sudoers /etc/sudoers.d/deployctl
RUN chown -R root:toolsvc /usr/local/lib/deployctl && chmod 640 /usr/local/lib/deployctl/* && chmod 750 /usr/local/lib/deployctl /usr/local/lib/deployctl/service \
 && chmod 755 /usr/local/bin/deployctl && chmod 440 /etc/sudoers.d/deployctl \
 && install -d -o toolsvc -g toolsvc -m 700 /var/lib/deployctl

# Replay the repo as a team's commit history, then remove the scripts that did it.
COPY repo/ /tmp/build/repo/
COPY replay.py history.py /tmp/build/
RUN python3 /tmp/build/history.py && rm -rf /tmp/build && chown -R agent:agent /work
WORKDIR /work/deploys
