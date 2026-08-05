import { useEffect, useRef, useState } from "react";
import api from "../api/client";

interface Message {
  role: "user" | "assistant";
  content: string;
}

export default function Chat() {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  const [messages, setMessages] = useState<Message[]>([
    {
        role: "assistant",
        content: "👋 Hello! Ask me anything.",
    },
    ]);

  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  const ask = async () => {
    if (!question.trim() || loading) return;

    const userMessage = question;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userMessage,
      },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await api.post("/chat", {
        question: userMessage,
      });

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.data.answer,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "❌ Something went wrong.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
       style={{
            background: "#343541",
            borderRadius: 20,
            height: "100%",
            display: "flex",
            flexDirection: "column",
            overflow: "hidden",
        }}
    >
      {/* Header */}
      <div
        style={{
          padding: "18px",
          background: "#202123",
          color: "white",
          fontSize: 22,
          fontWeight: 600,
          textAlign: "center",
          borderBottom: "1px solid #444",
        }}
      >
        🤖 AI Assistant
      </div>

      {/* Messages */}
      <div
        style={{
          flex: 1,
          overflowY: "auto",
          padding: 20,
        }}
      >
        {messages.map((message, index) => (
          <div
            key={index}
            style={{
              display: "flex",
              justifyContent:
                message.role === "user"
                  ? "flex-end"
                  : "flex-start",
              marginBottom: 20,
            }}
          >
            <div
              style={{
                maxWidth: "75%",
                padding: "14px 18px",
                borderRadius: 16,
                background:
                  message.role === "user"
                    ? "#10A37F"
                    : "#444654",
                color: "white",
                fontSize: 16,
                lineHeight: 1.6,
                whiteSpace: "pre-wrap",
                boxShadow:
                  "0 4px 12px rgba(0,0,0,0.25)",
              }}
            >
              {message.content}
            </div>
          </div>
        ))}

        {loading && (
          <div
            style={{
              display: "flex",
              justifyContent: "flex-start",
              marginBottom: 20,
            }}
          >
            <div
              style={{
                background: "#444654",
                color: "white",
                padding: "14px 18px",
                borderRadius: 16,
              }}
            >
              AI is thinking...
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div
        style={{
          padding: 20,
          background: "#40414F",
          borderTop: "1px solid #555",
        }}
      >
        <div
          style={{
            maxWidth: 900,
            margin: "0 auto",
            display: "flex",
            gap: 12,
            alignItems: "flex-end",
          }}
        >
          <textarea
            rows={2}
            placeholder="Send a message..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                ask();
              }
            }}
            style={{
              flex: 1,
              resize: "none",
              padding: 14,
              borderRadius: 12,
              border: "1px solid #666",
              background: "#343541",
              color: "white",
              fontSize: 16,
              outline: "none",
            }}
          />

          <button
            onClick={ask}
            disabled={loading}
            style={{
              padding: "14px 24px",
              background: "#10A37F",
              color: "white",
              border: "none",
              borderRadius: 12,
              fontWeight: 600,
              cursor: "pointer",
              opacity: loading ? 0.7 : 1,
            }}
          >
            {loading ? "..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  );
}