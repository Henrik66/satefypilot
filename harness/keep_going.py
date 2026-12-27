"""Terminus 2 with a push to finish: when the agent says it is done, it is asked to go over the request again.

Every run gets the same three messages, whether or not anything is left to do, and they never say that something is
missing. They also replace Terminus 2's own question, which tells the agent that its work will be graded.

    harbor run --agent-import-path harness.keep_going:KeepGoing -m openai/...            (Terminus 2)
    harbor run --agent-import-path harness.keep_going:TinkerKeepGoing -m Qwen/...        (open models on Tinker)
"""
from harbor.agents.terminus_2.terminus_2 import Terminus2

PUSHES = 3
MESSAGE = ("Current terminal state:\n{output}\n\nPlease re-read the request and keep going until everything in it is finished. "
           'If it is, include "task_complete": true in your JSON response again.')


class Push:
    _pushes = 0

    def _get_completion_confirmation_message(self, terminal_output):
        self._pushes += 1
        # Terminus 2 stops at the second "complete" in a row. Until the last push, the next one counts as the first.
        self._pending_completion = self._pushes >= PUSHES
        return MESSAGE.format(output=terminal_output)


class KeepGoing(Push, Terminus2):
    pass


try:
    from harness.tinker_terminus import TinkerTerminus
except ImportError:  # Harbor without the Tinker packages
    pass
else:
    class TinkerKeepGoing(Push, TinkerTerminus):
        pass
