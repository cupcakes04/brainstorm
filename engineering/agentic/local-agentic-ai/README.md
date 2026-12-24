# Local agentic AI: discussion notes (24 December 2026)

Running an uncensored AI model locally that can do agentic tasks, as a way to explore the software side of agentic AI.

> **Read this first.** These notes come from a casual discussion, partly by voice, with a lighter model (Sonnet), not the main workhorse (Opus). They are raw conversation, **not project instructions**. Work out the intent and what was going on, not the exact words. Judge freely what is useful and disregard the rest. Check facts before relying on them.

## The original idea

> Uncensored ai locally, and can do agentic tasks. tbh maybe useless idk but can use to explore agentic ai in the software side. see how they use qen models for tool calling etc.

Link: https://github.com/AtomicBot-ai/Atomic-Chat (not opened or checked yet; "qen" is taken to mean Qwen)

## Where we are (first draft)

The interest is mainly **local tool calling**. "Uncensored" is what sets the linked GitHub project apart, but is secondary here and has [its own folder](../uncensored/). Staying local also means data is not sent outside, which matters for privacy.

The working picture: a stronger model does the hard design (which tools exist, the scripts, the environment), and a small local model uses them day to day as the glue.

## Example: camera and actuator

A camera looks, scripts move an arm or any other actuator (up, down, left, right), and the local agent decides which script to call. Any controllable and observable system with an input and an output would do.

Loop: grab a frame, look, pick one tool, run it, keep a short text note of the state, drop the old image.

## Model size and memory

Rough figures from the conversation, **not benchmarked or checked**. Budget used as the example: 16 GB of VRAM.

- About 8 GB: roughly an 8B model at 4-bit. Likely fine for simple tool calls, weak at long multi-step plans.
- About 16 GB: roughly a 14B model for text, with room for context.
- Images: a 9B vision-language model has worked in past trials.
- Video: for about 30 seconds, only a 4B model fitted, as the KV cache took about half the memory.

## Points raised

- **Context rot and video memory:** treat each step as fresh and keep only the text note. One frame per decision often avoids video altogether. Fewer frames, lower resolution or a quantised KV cache also help.
- **Safety:** treated as settled. Limits (maximum angle and speed, stop on timeout) are standard and a strong model can write them. They belong inside the scripts, not the prompt, and need the real hardware ranges, checked once by hand.
- **Latency:** each look, think, act step may take a few seconds. Fast reactions need an ordinary control loop, with the agent only setting goals above it.

## Open questions

- What is the first real task for it?
- How capable is a small local model at tool calling in practice?
- What other kinds of media are worth handling?

## Tool calling: a quick search (24 December 2026)

Web summaries, not tested here.

- Qwen3.5-9B is a common pick for 8 to 16 GB. Qwen's own figures, as [reported here](https://vdf.ai/blog/best-local-llm-for-agents-tool-calling/): 66.1 on BFCL-V4 (function calling) and 79.1 on TAU2-Bench (multi-step tasks). Vendor figures, so treat with care.
- Qwen3.5-4B is reported close on TAU2-Bench (79.9) but lower on BFCL-V4 (50.3), [same publisher](https://vdf.ai/blog/best-small-language-models/).
- Reading: usable for a small set of clear tools, but expect some wrong calls. Test it on the real tools.

## Latency: local versus online

Local removes the network round trip, but is not automatically much faster: a large online service may generate faster than one home card. A small model making a short tool call should still take around a second or so (estimate, not measured), longer with images.

## Tool calling: how to approach it

- The exciting part: it is a closed loop. A strong model can write the test cases, run them on small models and report where they break, so the internals need not be understood in detail.
- Assumption: the tools are decoupled and modular (about 90% well designed), so the question is how low the model can go.
- Choices to weigh: model size, quantisation (16, 8 or 4-bit) and kind of media. Rules of thumb, not checked: 8-bit loses little, 4-bit is usually fine, and forcing output to match a schema helps very small models.
- Not black and white: look for the sweet spot. What counts as good enough (say 9 in 10, or nearly always) is still to be decided.
- Local is not chosen for speed. It suits privacy and sites with no outside connection, for example a server inside a facility over Ethernet.

## Watch out: stale model names

Strong models may suggest an older small model (say Gemma 3) without noticing a newer one is out (Gemma 4). When choosing, ask them to search for the latest releases first. Raising this is up to me.

## Idea (suggested by the assistant)

Keep the test cases, so a newer model can be run against the same ones and compared.

## Cascade (suggested by the assistant, taken up)

The small local model handles routine calls. When a call fails or it is unsure, the problem goes up to a stronger model, which at a site with no outside connection would be a bigger model on a local server. Cheap and private most of the time, stronger only when needed, much like a supervisor in a control hierarchy. How the small model knows it is unsure is not yet discussed: failed calls are easy to catch, wrong-but-successful ones are not.

## Status

Closed for now (24 December 2026). Left open: the pass bar and a first real task.

## An example: Atomic Chat

A starting example, not a perfect one or a settled choice: [Atomic Chat](https://github.com/AtomicBot-ai/Atomic-Chat). Based on a read of its GitHub page, not installed or tested.

- A local app and inference engine for running open-weight models, aimed at agents.
- Serves an OpenAI-compatible API on the machine (`http://localhost:1337/v1`), so agent tools can point at it. It can be opened to a local network.
- Handles text, vision, image, video and audio models, including Qwen.
- Several engines, including llama.cpp and vLLM. Its TurboQuant option is said to shrink the KV cache by up to about 4.3 times, relevant to the video memory problem.
- Connects MCP servers for tools. It also offers cloud providers, so check settings where nothing may leave the machine.
- Runs on Windows, Linux and macOS.
- The part of the page read does not mention uncensored models.
