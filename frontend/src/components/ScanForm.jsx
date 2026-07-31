import { useState } from "react";
import api from "../services/api";

import {
  FaRobot,
  FaBug,
  FaSearch,
  FaShieldAlt,
  FaExclamationTriangle,
  FaTools
} from "react-icons/fa";

function ScanForm({ onScanComplete }) {

  const [target, setTarget] = useState("");
  const [attackType, setAttackType] = useState("SQL Injection");

  const [loading, setLoading] = useState(false);
  const [scanResult, setScanResult] = useState(null);
  const [progress, setProgress] = useState([]);
  const [progressPercent, setProgressPercent] = useState(0);

  const scanSteps = [

    {
      title: "Attacker AI",
      icon: <FaRobot />
    },

    {
      title: "Payload Generator",
      icon: <FaBug />
    },

    {
      title: "Scanner Engine",
      icon: <FaSearch />
    },

    {
      title: "Defender AI",
      icon: <FaShieldAlt />
    },

    {
      title: "Risk Analyzer",
      icon: <FaExclamationTriangle />
    },

    {
      title: "Patch Generator",
      icon: <FaTools />
    }

  ];

  const startScan = async () => {

    if (!target.trim()) {
      alert("Please enter a target URL.");
      return;
    }

    setLoading(true);
    setScanResult(null);
    setProgress([]);
    setProgressPercent(0);

    try {

      for (let i = 0; i < scanSteps.length; i++) {

        await new Promise((resolve) => setTimeout(resolve, 500));

        // FIXED
        setProgress((prev) => [...prev, scanSteps[i].title]);
        setProgressPercent(
            Math.round(((i + 1) / scanSteps.length) * 100)
        );

      }

      const response = await api.post("/scan", {
        target,
        attack_type: attackType
      });

      setScanResult(response.data);

      if (onScanComplete) {
        onScanComplete();
      }

    } catch (error) {

      console.log(error);

      alert("Scan Failed.");

    }

    setLoading(false);

  };

  return (

    <>

      <div className="scan-form">

        <h2>Start New Scan</h2>

        <input
          type="text"
          placeholder="Enter Target URL (https://example.com)"
          value={target}
          onChange={(e) => setTarget(e.target.value)}
        />

        <select
          value={attackType}
          onChange={(e) => setAttackType(e.target.value)}
        >
          <option>SQL Injection</option>
          <option>XSS</option>
          <option>Prompt Injection</option>
          <option>Command Injection</option>
          <option>SSRF</option>
          <option>Local File Inclusion</option>
          <option>Fuzzing</option>
        </select>

        <button
          onClick={startScan}
          disabled={loading}
        >
          {loading ? "Scanning..." : "Start Scan"}
        </button>

      </div>

      {loading && (

        <div className="scan-progress">

          <h2>Scanning Progress</h2>
          <div className="progress-bar">

            <div
              className="progress-fill"
              style={{
                width: `${progressPercent}%`
              }}
            />

          </div>

          <p className="progress-text">

            {progressPercent}% Completed

          </p>

          {scanSteps.map((step, index) => (

            <div
              key={index}
              className="progress-item"
            >

              <span>

                {progress.includes(step.title)
                  ? "✅"
                  : "⏳"}

              </span>

              <span
                style={{
                  marginLeft: "12px",
                  marginRight: "12px",
                  color: "#1565C0"
                }}
              >
                {step.icon}
              </span>

              <span>{step.title}</span>

            </div>

          ))}

        </div>

      )}

      {scanResult && (

        <div className="scan-result">
          <div className="summary-grid">

  <div className="summary-card">

    <h4>Target</h4>

    <p>{scanResult.target}</p>

  </div>

  <div className="summary-card">

    <h4>Attack Type</h4>

    <p>{scanResult.attack_type}</p>

  </div>

  <div className="summary-card">

    <h4>Risk</h4>

    <span
      className={`risk-badge ${
        scanResult.risk.includes("Critical")
          ? "risk-critical"
          : scanResult.risk.includes("High")
          ? "risk-high"
          : scanResult.risk.includes("Medium")
          ? "risk-medium"
          : "risk-low"
      }`}
    >
      {scanResult.risk.split("\n")[0]}
    </span>

  </div>

  <div className="summary-card">

    <h4>Status</h4>

    <p
      style={{
        color: "#2E7D32",
        fontWeight: "bold"
      }}
    >
      Completed ✓
    </p>

  </div>

</div>

  <h2>Security Scan Report</h2>

  <div className="result-card">

    <h4>AI Analysis</h4>

    <p style={{ whiteSpace: "pre-wrap" }}>

      {scanResult.analysis}

    </p>

  </div>

  <div className="result-card">

    <h4>Patch Recommendation</h4>

    <p style={{ whiteSpace: "pre-wrap" }}>

      {scanResult.patch}

    </p>
    <hr />

<div
  style={{
    marginTop: "25px",
    textAlign: "center"
  }}
>

  <button
    className="report-btn"
    onClick={() =>
  window.open(
    `http://127.0.0.1:8000/reports/pdf/${scanResult.scan_id}`,
    "_blank"
  )
}
  >
    Generate PDF Report
  </button>

</div>

  </div>

</div>
            


      )}

    </>

  );

}

export default ScanForm;