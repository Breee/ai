// Langfuse telemetry for voice plugin.
// Fire-and-forget: never blocks TTS, never throws.

const BATCH_SIZE = 10;
const FLUSH_INTERVAL_MS = 5000;

export function createTelemetry(config, logger) {
  if (!config?.host || !config?.publicKey || !config?.secretKey) {
    return { trace: () => {}, shutdown: () => Promise.resolve() };
  }

  const auth = Buffer.from(
    `${config.publicKey}:${config.secretKey}`,
  ).toString("base64");

  const headers = {
    "Content-Type": "application/json",
    Authorization: `Basic ${auth}`,
  };

  const endpoint = config.host.replace(/\/+$/, "") + "/api/public/ingestion";

  let queue = [];
  let flushTimer = null;

  function enqueue(item) {
    queue.push(item);
    if (queue.length >= BATCH_SIZE) flush();
    else scheduleFlush();
  }

  function scheduleFlush() {
    if (flushTimer) return;
    flushTimer = setTimeout(() => {
      flushTimer = null;
      flush();
    }, FLUSH_INTERVAL_MS);
  }

  async function flush() {
    if (queue.length === 0) return;
    const batch = queue.splice(0, BATCH_SIZE);
    try {
      const resp = await fetch(endpoint, {
        method: "POST",
        headers,
        body: JSON.stringify({ batch }),
        signal: AbortSignal.timeout(5000),
      });
      if (!resp.ok) {
        logger?.log?.(
          "TELEMETRY",
          `Langfuse flush failed status=${resp.status}`,
          "warn",
        );
      }
    } catch (err) {
      logger?.log?.("TELEMETRY", `Langfuse flush error: ${err.message}`, "warn");
    }
  }

  function trace({ id, name, input, output, metadata, model, usage, startTime, endTime }) {
    const traceId = id || crypto.randomUUID();
    const spanId = crypto.randomUUID();
    const now = startTime || new Date().toISOString();

    // Trace event
    enqueue({
      id: traceId,
      type: "trace-create",
      timestamp: now,
      properties: {
        name,
        metadata,
      },
    });

    // Generation span (the LLM normalization call)
    if (model || usage) {
      enqueue({
        id: spanId,
        type: "generation-create",
        timestamp: now,
        properties: {
          traceId,
          name: name || "tts-normalize",
          model,
          usage: usage
            ? {
                input: usage.promptTokens || 0,
                output: usage.completionTokens || 0,
                total: (usage.promptTokens || 0) + (usage.completionTokens || 0),
              }
            : undefined,
          input: truncate(input, 4000),
          output: truncate(output, 4000),
          startTime: now,
          endTime: endTime || new Date().toISOString(),
          level: "DEFAULT",
        },
      });
    } else {
      // Simple event (piper speak, etc.)
      enqueue({
        id: spanId,
        type: "event",
        timestamp: now,
        properties: {
          traceId,
          name: name || "tts-event",
          input: truncate(input, 4000),
          output: truncate(output, 4000),
          metadata,
        },
      });
    }
  }

  async function shutdown() {
    if (flushTimer) {
      clearTimeout(flushTimer);
      flushTimer = null;
    }
    await flush();
  }

  return { trace, shutdown };
}

function truncate(str, max) {
  if (!str || typeof str !== "string") return str;
  return str.length > max ? str.slice(0, max) + "...(truncated)" : str;
}
