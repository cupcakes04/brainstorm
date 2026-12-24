# Uncensored models

Local models with the usual safety refusals removed or reduced.

A placeholder, to be discussed another time. Came out of [local agentic AI](../local-agentic-ai/).

## Practical use: media

- Personal creative media with mature themes, where giving context often does not help with mainstream models.
- Themes: violence, sexual content, dark themes.
- Warnings: made-up material involving adults only. No real people, nothing involving minors, and nothing that hurts anyone.

## Practical use: work (more of a backup)

A normal model often handles these once the context is explained, so uncensored is only a fallback.

- Security work, such as testing your own systems.
- Camera footage with people in it, such as describing what someone is doing in front of a robot.
- Medical or forensic questions, where graphic detail is normal.

## Tradeoff (raised by the assistant)

- Uncensored versions are made by retraining or editing a normal model, which can cost some quality. Tool calling may suffer, since it needs precise formatting (not checked for any particular model).
- If one is used for agent work, test its tool calling with the same test cases as the others.
- One option: a normal model runs the tools, and the uncensored one handles only the mature-content jobs.
