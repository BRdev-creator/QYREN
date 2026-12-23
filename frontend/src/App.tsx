import { useState, type FormEvent } from "react";
import { sendMessage, type ChatMessage } from "./services/chat";

export default function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const text = draft.trim();
    if (!text || busy) return;
    const next = [...messages, { role: "user" as const, content: text }];
    setMessages(next);
    setDraft("");
    setError("");
    setBusy(true);
    try {
      const reply = await sendMessage(next);
      setMessages([...next, { role: "assistant", content: reply }]);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <a className="wordmark" href="/">QYREN<span>.</span></a>
        <span className="status"><i /> FOUNDATION BUILD</span>
      </header>
      <section className="conversation" aria-live="polite">
        {messages.length === 0 ? (
          <div className="welcome">
            <p className="eyebrow">A SPACE TO THINK OUT LOUD</p>
            <h1>Good conversations<br />start here.</h1>
            <p className="welcome-copy">I'm QYREN. What's on your mind?</p>
          </div>
        ) : (
          <div className="message-list">
            {messages.map((message, index) => (
              <article className={`message ${message.role}`} key={index}>
                <span className="message-role">{message.role === "assistant" ? "QYREN" : "YOU"}</span>
                <p>{message.content}</p>
              </article>
            ))}
            {busy && <p className="thinking">QYREN is thinking…</p>}
          </div>
        )}
      </section>
      <section className="composer-wrap">
        {error && <p className="error" role="alert">{error}</p>}
        <form className="composer" onSubmit={handleSubmit}>
          <textarea
            value={draft}
            onChange={(event) => setDraft(event.target.value)}
            placeholder="Write what's on your mind…"
            aria-label="Message QYREN"
            rows={1}
            maxLength={4000}
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                event.currentTarget.form?.requestSubmit();
              }
            }}
          />
          <button type="submit" disabled={busy || !draft.trim()} aria-label="Send message">↑</button>
        </form>
        <p className="disclaimer">QYREN is an early build. Responses may be imperfect.</p>
      </section>
    </main>
  );
}
