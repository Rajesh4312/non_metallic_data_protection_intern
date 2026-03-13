import React, { useState } from 'react';
import axios from 'axios';
import { FaCheckCircle, FaTimesCircle } from 'react-icons/fa';
import '../App.css';

const EncryptFile = () => {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");
  const [isSuccess, setIsSuccess] = useState(null);
  const [hovered, setHovered] = useState(false); // For hover effect

  const handleUpload = async () => {
    if (!file) {
      setStatus("Please select a file to encrypt.");
      setIsSuccess(false);
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post("http://localhost:5000/encrypt", formData);
      setStatus(`Encrypted! Hash: ${res.data.hash}`);
      setIsSuccess(true);
    } catch (err) {
      console.error(err);
      setStatus("Encryption failed: " + (err.response?.data?.error || "Server error"));
      setIsSuccess(false);
    }
  };

  return (
    <div style={styles.wrapper}>
      <div style={styles.card}>
        <h2 style={styles.title}>🔐 Encrypt File</h2>

        <input type="file" onChange={(e) => setFile(e.target.files[0])} />

        <button
          onClick={handleUpload}
          style={{
            ...styles.button,
            backgroundColor: hovered ? "#4b00cc" : "#6200ee",
            transform: hovered ? "scale(1.03)" : "scale(1)"
          }}
          onMouseEnter={() => setHovered(true)}
          onMouseLeave={() => setHovered(false)}
        >
          Encrypt
        </button>

        {status && (
          <p style={{ ...styles.message, color: isSuccess ? "green" : "red" }}>
            {isSuccess ? <FaCheckCircle /> : <FaTimesCircle />} {status}
          </p>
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

export default EncryptFile;
