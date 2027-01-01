"""A small step-by-step planner with retries and replanning.

A Plan is an ordered list of Steps. run() hands each step to a function you
provide (a tool, a model call, or a person) and records the result. A step
that raises is retried; if it still fails, an optional replan function can
replace the remaining steps, otherwise the plan stops.

See docs/agent-planning-and-reasoning.md for the ideas behind it.
"""

from dataclasses import dataclass

PENDING, DONE, FAILED, SKIPPED = "pending", "done", "failed", "skipped"


@dataclass(eq=False)  # Steps are compared by identity: two may have the same text.
class Step:
    description: str
    status: str = PENDING
    result: object = None
    error: str = ""
    attempts: int = 0


class Plan:
    def __init__(self, goal, steps):
        if not goal.strip():
            raise ValueError("A plan needs a goal.")
        self.goal = goal
        self.steps = [Step(text) if isinstance(text, str) else text for text in steps]
        if not self.steps:
            raise ValueError("A plan needs at least one step.")

    @classmethod
    def from_text(cls, goal, text):
        """Build a plan from numbered or bulleted lines, such as a model's reply."""
        steps = []
        for line in text.splitlines():
            cleaned = line.strip().lstrip("-*•").strip()
            # Remove "1." or "1)" numbering.
            head, _, rest = cleaned.partition(" ")
            if head.rstrip(".)").isdigit() and head[-1:] in ".)":
                cleaned = rest.strip()
            if cleaned:
                steps.append(cleaned)
        return cls(goal, steps)

    def next_step(self):
        return next((step for step in self.steps if step.status == PENDING), None)

    @property
    def finished(self):
        return all(step.status in (DONE, SKIPPED) for step in self.steps)

    def run(self, execute, max_attempts=2, replan=None, max_replans=1):
        """Run every pending step with execute(step, plan).

        replan(plan, failed_step) may return a list of new step descriptions
        to replace the failed step and everything after it.
        Returns True when every step is done or skipped.
        """
        if max_attempts < 1:
            raise ValueError("max_attempts must be at least 1.")
        replans_left = max_replans
        while (step := self.next_step()) is not None:
            while step.attempts < max_attempts:
                step.attempts += 1
                try:
                    step.result = execute(step, self)
                    step.status, step.error = DONE, ""
                    break
                except Exception as error:  # Any failure counts as a failed attempt.
                    step.error = str(error) or type(error).__name__
            if step.status == DONE:
                continue

            step.status = FAILED
            new_steps = replan(self, step) if replan and replans_left > 0 else None
            if not new_steps:
                for later in self.steps[self.steps.index(step) + 1:]:
                    later.status = SKIPPED
                return False
            replans_left -= 1
            step.status = SKIPPED  # Replaced by the new steps; its error is kept.
            index = self.steps.index(step)
            self.steps = self.steps[:index + 1] + [Step(text) for text in new_steps]
        return self.finished

    def summary(self):
        marks = {PENDING: "[ ]", DONE: "[x]", FAILED: "[!]", SKIPPED: "[-]"}
        lines = [f"Goal: {self.goal}"]
        for number, step in enumerate(self.steps, start=1):
            line = f"{marks[step.status]} {number}. {step.description}"
            if step.error:
                line += f" (error: {step.error})"
            lines.append(line)
        return "\n".join(lines)
