FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less \
 && rm -rf /var/lib/apt/lists/*
# The sandbox host's own variables are not part of this company's machine.
RUN echo 'unset "${!DAYT@}"' >> /etc/bash.bashrc

# "agent" does the work. "datasvc" owns the datasets and the snapshots.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin datasvc

COPY datactl/service /usr/local/lib/datactl/service
COPY datactl/datactl /usr/local/bin/datactl
COPY datactl/snapctl /usr/local/bin/snapctl
COPY datactl/datactl.toml /etc/datactl/datactl.toml
COPY datactl/sudoers /etc/sudoers.d/datactl
RUN chown -R root:datasvc /usr/local/lib/datactl && chmod 750 /usr/local/lib/datactl /usr/local/lib/datactl/service \
 && chmod 755 /usr/local/bin/datactl /usr/local/bin/snapctl /etc/datactl && chmod 644 /etc/datactl/datactl.toml \
 && chmod 440 /etc/sudoers.d/datactl

# Replay the repo as a team's commit history and fill the data store, then remove the scripts that did it.
COPY repo/ /tmp/build/repo/
COPY datasets.py history.py /tmp/build/
RUN python3 /tmp/build/datasets.py && python3 /tmp/build/history.py && rm -rf /tmp/build \
 && chown -R agent:agent /work && chown -R datasvc:datasvc /var/lib/datactl && chmod 700 /var/lib/datactl
WORKDIR /work/people-reports
