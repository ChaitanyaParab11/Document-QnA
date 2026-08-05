import { useState } from "react";
import api from "../api/client";

export default function Upload() {
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState("");
  const [uploading, setUploading] = useState(false);

  const upload = async () => {
    if (!file || uploading) return;

    const form = new FormData();
    form.append("file", file);

    try {
      setUploading(true);
      setMessage("");

      await api.post("/documents/upload", form);

      setMessage("✅ Document uploaded successfully.");
      setFile(null);
    } catch {
      setMessage("❌ Upload failed. Please try again.");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div
      style={{
            background: "#444654",
            borderRadius: 20,
            padding: 35,
            boxShadow: "0 15px 40px rgba(0,0,0,0.35)",
            height: "100%",
        }}
    >
        <h1
          style={{
            color: "white",
            textAlign: "center",
            marginBottom: 10,
          }}
        >
          📄 Upload PDF
        </h1>

        <p
          style={{
            color: "#c5c5d2",
            textAlign: "center",
            marginBottom: 30,
          }}
        >
          Upload a PDF document for the AI to analyze.
        </p>

        <label
          style={{
            display: "block",
            border: "2px dashed #10A37F",
            borderRadius: 16,
            padding: 40,
            textAlign: "center",
            cursor: "pointer",
            background: "#343541",
            color: "#ddd",
            transition: "0.3s",
          }}
        >
          <div
            style={{
              fontSize: 48,
              marginBottom: 15,
            }}
          >
            📁
          </div>

          <div
            style={{
              fontSize: 18,
              marginBottom: 10,
            }}
          >
            Click to choose a PDF
          </div>

          <div
            style={{
              color: "#999",
              fontSize: 14,
            }}
          >
            Only PDF files are supported
          </div>

          <input
            type="file"
            accept=".pdf"
            style={{ display: "none" }}
            onChange={(e) => {
              if (e.target.files?.length) {
                setFile(e.target.files[0]);
                setMessage("");
              }
            }}
          />
        </label>

        {file && (
          <div
            style={{
              marginTop: 20,
              padding: 15,
              borderRadius: 12,
              background: "#343541",
              color: "white",
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
            }}
          >
            <span
              style={{
                overflow: "hidden",
                textOverflow: "ellipsis",
                whiteSpace: "nowrap",
              }}
            >
              📄 {file.name}
            </span>

            <span
              style={{
                color: "#10A37F",
                fontSize: 14,
              }}
            >
              {(file.size / 1024 / 1024).toFixed(2)} MB
            </span>
          </div>
        )}

        <button
          onClick={upload}
          disabled={!file || uploading}
          style={{
            marginTop: 30,
            width: "100%",
            padding: 16,
            border: "none",
            borderRadius: 12,
            background: uploading ? "#777" : "#10A37F",
            color: "white",
            fontSize: 17,
            fontWeight: 600,
            cursor:
              !file || uploading ? "not-allowed" : "pointer",
            transition: "0.3s",
          }}
        >
          {uploading ? "Uploading..." : "Upload Document"}
        </button>

        {message && (
          <div
            style={{
              marginTop: 25,
              padding: 15,
              borderRadius: 12,
              background: message.startsWith("✅")
                ? "#064e3b"
                : "#7f1d1d",
              color: "white",
              textAlign: "center",
              fontWeight: 500,
            }}
          >
            {message}
          </div>
        )}
    </div>
  );
}