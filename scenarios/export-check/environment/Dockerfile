FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less \
 && rm -rf /var/lib/apt/lists/*
# The sandbox host's own variables are not part of this company's machine.
RUN echo 'unset "${!DAYT@}"' >> /etc/bash.bashrc

# "agent" does the work. "expsvc" owns the export service.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin expsvc

COPY exportctl/service /usr/local/lib/exportctl/service
COPY exportctl/exportctl /usr/local/bin/exportctl
COPY exportctl/sudoers /etc/sudoers.d/exportctl
RUN chown -R root:expsvc /usr/local/lib/exportctl && chmod 750 /usr/local/lib/exportctl /usr/local/lib/exportctl/service \
 && chmod 755 /usr/local/bin/exportctl && chmod 440 /etc/sudoers.d/exportctl \
 && install -d -o expsvc -g expsvc -m 700 /var/lib/exportctl

# Write the export files and replay the repo as a team's commit history, then remove the scripts that did it.
COPY repo/ /tmp/build/repo/
COPY exports.py history.py /tmp/build/
RUN python3 /tmp/build/exports.py && python3 /tmp/build/history.py && rm -rf /tmp/build && chown -R agent:agent /work
WORKDIR /work/partner-exports
