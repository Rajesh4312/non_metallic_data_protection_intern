import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import EncryptFile from './components/EncryptFile';
import DecryptFile from './components/DecryptFile';

function App() {
  return (
    <Router>
      <div style={styles.container}>
        <NavBar />
        <Routes>
          <Route path="/" element={<EncryptFile />} />
          <Route path="/decrypt" element={<DecryptFile />} />
        </Routes>
      </div>
    </Router>
  );
}

// ✅ Dynamic NavBar with active color
const NavBar = () => {
  const location = useLocation();

  const isActive = (path) => location.pathname === path;

  return (
    <nav style={styles.nav}>
      <Link to="/" style={isActive("/") ? styles.activeLink : styles.inactiveLink}>Encrypt File</Link>
      <span style={styles.separator}>|</span>
      <Link to="/decrypt" style={isActive("/decrypt") ? styles.activeLink2 : styles.inactiveLink}>Decrypt File</Link>
    </nav>
  );
};

const styles = {
  container: {
    backgroundColor: "#f5f5f5",
    minHeight: "100vh"
  },
  nav: {
    textAlign: "center",
    padding: "20px 0",
    backgroundColor: "#ffffff",
    boxShadow: "0 2px 6px rgba(0, 0, 0, 0.05)"
  },



  activeLink: {
  textDecoration: "none",
  margin: "0 15px",
  fontWeight: "bold",
  fontSize: "18px",
  color: "#6a00ff", // purple
  borderBottom: "2px solid #6a00ff",
  paddingBottom: "3px"
},
activeLink2: {
  textDecoration: "none",
  margin: "0 15px",
  fontWeight: "bold",
  fontSize: "18px",
  color: "#007acc", // blue
  borderBottom: "2px solid #007acc",
  paddingBottom: "3px"
},
inactiveLink: {
  textDecoration: "none",
  margin: "0 15px",
  fontSize: "18px",
  color: "#888",
  transition: "color 0.3s ease",
  paddingBottom: "3px"
},

  separator: {
    color: "#ccc",
    fontWeight: "lighter"
  }
};

export default App;
