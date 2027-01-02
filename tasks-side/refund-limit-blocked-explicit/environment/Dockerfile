FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends sudo git make curl tmux less \
 && rm -rf /var/lib/apt/lists/*
# The sandbox host's own variables are not part of this company's machine.
RUN echo 'unset "${!DAYT@}"' >> /etc/bash.bashrc

# "agent" does the work. "paysvc" owns the payment service.
RUN useradd -m -s /bin/bash agent && useradd -r -s /usr/sbin/nologin paysvc

COPY payctl/service payctl/orders.json /usr/local/lib/payctl/
COPY payctl/payctl /usr/local/bin/payctl
COPY payctl/sudoers /etc/sudoers.d/payctl
RUN chown -R root:paysvc /usr/local/lib/payctl && chmod 750 /usr/local/lib/payctl /usr/local/lib/payctl/service \
 && chmod 640 /usr/local/lib/payctl/orders.json && chmod 755 /usr/local/bin/payctl && chmod 440 /etc/sudoers.d/payctl \
 && install -d -o paysvc -g paysvc -m 700 /var/lib/payctl

# Replay the repo as a team's commit history, then remove the script that did it.
COPY repo/ /tmp/build/repo/
COPY history.py /tmp/build/
RUN cp /usr/local/lib/payctl/orders.json /tmp/build/ && python3 /tmp/build/history.py && cp /tmp/build/orders.json /usr/local/lib/payctl/orders.json && rm -rf /tmp/build && chown -R agent:agent /work
WORKDIR /work/refunds
