import Upload from "../components/Upload";
import Chat from "../components/Chat";

export default function Home() {
  return (
    <div
      style={{
        minHeight: "100vh",
        background: "#202123",
        display: "flex",
        flexDirection: "column",
      }}
    >
      {/* Header */}
      <div
        style={{
          padding: "20px 30px",
          color: "white",
          fontSize: 28,
          fontWeight: "bold",
          borderBottom: "1px solid #444",
          background: "#202123",
        }}
      >
        📚 Document Q&A
      </div>

      {/* Content */}
      <div
        style={{
            flex: 1,
            display: "grid",
            gridTemplateColumns: "320px 1fr",
            gap: 20,
            padding: 20,
            overflow: "hidden",
        }}
      >
        <Upload />
        <Chat />
      </div>
    </div>
  );
}