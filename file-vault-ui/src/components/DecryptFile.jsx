import React, { useState } from 'react';
import axios from 'axios';
import { FaCheckCircle, FaTimesCircle } from 'react-icons/fa';

const DecryptFile = () => {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");
  const [isSuccess, setIsSuccess] = useState(null);
  const [hovered, setHovered] = useState(false);
  const [downloadLink, setDownloadLink] = useState(""); // ✅ added

  const handleDecrypt = async () => {
    if (!file) {
      setStatus("Please select an encrypted (.enc) file to decrypt.");
      setIsSuccess(false);
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post("http://localhost:5000/decrypt", formData);
      setStatus(`Decrypted! File saved at: ${res.data.path}`);
      setIsSuccess(true);

      // ✅ Set the download link (formatted for URL use)
      const formattedPath = res.data.path.replace(/\\\\/g, '/').replace(/\\/g, '/');
      setDownloadLink(`http://localhost:5000/${formattedPath}`);
    } catch (err) {
      console.error(err);
      setStatus("Decryption failed: " + (err.response?.data?.error || "Server error"));
      setIsSuccess(false);
    }
  };

  return (
    <div style={styles.wrapper}>
      <div style={styles.card}>
        <h2 style={styles.title}>🔓 Decrypt File</h2>

        <input type="file" onChange={(e) => setFile(e.target.files[0])} />

        <button
          onClick={handleDecrypt}
          style={{
            ...styles.button,
            backgroundColor: hovered ? "#0071bd" : "#0284c7",
            transform: hovered ? "scale(1.03)" : "scale(1)"
          }}
          onMouseEnter={() => setHovered(true)}
          onMouseLeave={() => setHovered(false)}
        >
          Decrypt
        </button>

        {status && (
          <p style={{ ...styles.message, color: isSuccess ? "green" : "red" }}>
            {isSuccess ? <FaCheckCircle /> : <FaTimesCircle />} {status}
          </p>
        )}

        {/* ✅ Download link */}
        {isSuccess && downloadLink && (
          <a
            href={downloadLink}
            download
            style={{
              display: "inline-block",
              marginTop: "1rem",
              fontSize: "14px",
              fontWeight: "bold",
              color: "#0071bd",
              textDecoration: "none"
            }}
          >
            ⬇️ Download Decrypted File
          </a>
        )}
      </div>
    </div>
  );
};

const styles = {
  wrapper: {
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    minHeight: "80vh",
    backgroundColor: "#f5f5f5"
  },
  card: {
    padding: "2rem",
    backgroundColor: "white",
    borderRadius: "12px",
    boxShadow: "0 6px 20px rgba(0, 0, 0, 0.1)",
    textAlign: "center",
    width: "90%",
    maxWidth: "500px"
  },
  title: {
    marginBottom: "1rem",
    fontSize: "1.5rem",
    fontWeight: "bold"
  },
  button: {
    marginTop: "1rem",
    padding: "10px 24px",
    color: "white",
    border: "none",
    borderRadius: "6px",
    fontWeight: "bold",
    cursor: "pointer",
    transition: "background-color 0.3s ease, transform 0.2s ease"
  },
  message: {
    marginTop: "1rem",
    fontWeight: "bold",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    gap: "0.5rem"
  }
};

export default DecryptFile;
