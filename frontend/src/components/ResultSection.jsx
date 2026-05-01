import React from "react";

export default function ResultSection({ jobData, phase, jobId, onReset, apiBase }) {
  if (phase === "error") {
    return (
      <div style={{ maxWidth: 600, margin: "0 auto", textAlign: "center", padding: "40px 20px" }}>
        <div style={{ fontSize: 64, marginBottom: 16 }}>❌</div>
        <h2 style={{ fontSize: 24, marginBottom: 12, color: "#ef4444" }}>Processing Failed</h2>
        <p style={{ color: "#8896b0", marginBottom: 8, fontSize: 13 }}>
          {jobData?.error
            ? jobData.error.split('\n')[0].substring(0, 200)
            : "An unexpected error occurred."}
        </p>
        <details style={{ marginTop: 12, textAlign: "left" }}>
          <summary style={{ color: "#4f8ef7", cursor: "pointer", fontSize: 13 }}>
            Show full error details
          </summary>
          <pre style={{
            marginTop: 8, padding: 12,
            background: "#0a0e1a", borderRadius: 8,
            fontSize: 11, color: "#8896b0",
            overflowX: "auto", whiteSpace: "pre-wrap",
            maxHeight: 200, overflowY: "auto"
          }}>
            {jobData?.error}
          </pre>
        </details>
        <button
          onClick={onReset}
          style={{
            marginTop: 24, padding: "12px 28px",
            background: "#1a2234", border: "1px solid #2a3550",
            borderRadius: 10, color: "#e8edf5", fontSize: 15, cursor: "pointer"
          }}
        >
          ← Try Again
        </button>
      </div>
    );
  }

  const downloadUrl = jobData?.output_file
    ? `${apiBase}/download/${jobData.output_file}`
    : null;

  return (
    <div style={{ maxWidth: 700, margin: "0 auto", padding: "20px" }}>
      <div style={{ textAlign: "center", marginBottom: 40 }}>
        <div style={{ fontSize: 64, marginBottom: 16 }}>🎉</div>
        <h2 style={{ fontSize: 28, fontWeight: 500, marginBottom: 8, color: "#e8edf5" }}>
          Audio Description Generated!
        </h2>
        <p style={{ color: "#8896b0" }}>
          Language: <strong style={{ color: "#4f8ef7" }}>{jobData?.language || "English"}</strong>
        </p>
      </div>

      {jobData?.description_en && (
        <div style={{
          background: "#111827", border: "1px solid #2a3550",
          borderRadius: 12, padding: "20px 24px", marginBottom: 16
        }}>
          <p style={{ fontSize: 12, color: "#8896b0", marginBottom: 8, fontFamily: "monospace" }}>
            🇬🇧 ENGLISH DESCRIPTION
          </p>
          <p style={{ fontSize: 15, lineHeight: 1.7, color: "#e8edf5" }}>
            {jobData.description_en}
          </p>
        </div>
      )}

      {jobData?.description_translated && (
        <div style={{
          background: "#111827", border: "1px solid rgba(79,142,247,0.4)",
          borderRadius: 12, padding: "20px 24px", marginBottom: 24
        }}>
          <p style={{ fontSize: 12, color: "#4f8ef7", marginBottom: 8, fontFamily: "monospace" }}>
            🌐 {(jobData?.language || "TRANSLATED").toUpperCase()} DESCRIPTION
          </p>
          <p style={{ fontSize: 15, lineHeight: 1.7, color: "#e8edf5" }}>
            {jobData.description_translated}
          </p>
        </div>
      )}

      {downloadUrl && (
        <div style={{
          background: "rgba(79,142,247,0.08)", border: "1px solid rgba(79,142,247,0.3)",
          borderRadius: 16, padding: "28px", textAlign: "center", marginBottom: 24
        }}>
          <p style={{ fontSize: 16, marginBottom: 20, color: "#e8edf5" }}>
            📥 Download your video with audio description
          </p>
          <a
            href={downloadUrl}
            download
            style={{
              display: "inline-block", padding: "14px 40px",
              background: "linear-gradient(135deg, #4f8ef7, #7c5cfc)",
              borderRadius: 10, color: "#fff",
              textDecoration: "none", fontSize: 16, fontWeight: 600
            }}
          >
            Download Video (MP4)
          </a>
        </div>
      )}

      <div style={{ textAlign: "center" }}>
        <button
          onClick={onReset}
          style={{
            padding: "12px 28px", background: "#111827",
            border: "1px solid #2a3550", borderRadius: 10,
            color: "#e8edf5", fontSize: 15, cursor: "pointer"
          }}
        >
          ← Process Another Video
        </button>
      </div>
    </div>
  );
}
