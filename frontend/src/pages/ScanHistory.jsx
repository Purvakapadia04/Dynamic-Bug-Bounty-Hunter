import "../App.css";
import { useEffect, useState } from "react";
import api, { deleteScan } from "../services/api";

function ScanHistory() {

  const [scans, setScans] = useState([]);

  const [selectedScan, setSelectedScan] = useState(null);

  useEffect(() => {

    fetchScans();

  }, []);

  const fetchScans = async () => {

    try {

      const response = await api.get("/scans");

      setScans(response.data);

      if (response.data.length > 0) {

        setSelectedScan(response.data[0]);

      }

    }

    catch (error) {

      console.log(error);

    }

  };

  const handleDelete = async (id) => {

    const confirmDelete = window.confirm(
      "Delete this scan?"
    );

    if (!confirmDelete) return;

    try {

      await deleteScan(id);

      fetchScans();

    }

    catch (error) {

      console.log(error);

    }

  };

  return (

    <>

      <header className="header">

        <h1>Scan History</h1>

        <p>

          View all completed vulnerability scans.

        </p>

      </header>

      <div className="table-section">

        <table>

          <thead>

            <tr>

              <th>ID</th>

              <th>Target</th>

              <th>Attack</th>

              <th>Risk</th>

              <th>Status</th>

              <th>Actions</th>

            </tr>

          </thead>

          <tbody>

            {scans.map((scan) => (

              <tr

                key={scan.id}

                onClick={() => setSelectedScan(scan)}

                style={{
                  cursor: "pointer",
                  background:
                    selectedScan?.id === scan.id
                      ? "#E3F2FD"
                      : "white"
                }}

              >

                <td>{scan.id}</td>

                <td>{scan.target}</td>

                <td>{scan.attack_type}</td>

                <td>

                  {scan.risk
                    .replace(/\*\*/g, "")
                    .replace(/\./g, "")
                    .split("\n")[0]
                    .trim()}

                </td>

                <td>

                  <span className="status-badge completed">

                    {scan.status}

                  </span>

                </td>

                <td>

                  <button

                    className="report-btn"

                    onClick={(e) => {

                      e.stopPropagation();

                      window.open(

                        `http://127.0.0.1:8000/reports/pdf/${scan.id}`,

                        "_blank"

                      );

                    }}

                  >

                    Download

                  </button>

                  <button

                    className="delete-btn"

                    style={{ marginLeft: "10px" }}

                    onClick={(e) => {

                      e.stopPropagation();

                      handleDelete(scan.id);

                    }}

                  >

                    🗑️

                  </button>

                </td>

              </tr>

            ))}

          </tbody>

        </table>

      </div>

      {selectedScan && (

        <section className="analysis-container">

          <div className="analysis-box">

            <h2>AI Analysis</h2>

            <p style={{ whiteSpace: "pre-wrap" }}>

              {(selectedScan.analysis || "")
                .replace(/\*\*/g, "")
                .replace(/\*/g, "")}

            </p>

          </div>

          <div className="patch-box">

            <h2>Patch Recommendation</h2>

            <ul>

              {(selectedScan.patch || "")
                .replace(/\*\*/g, "")
                .split("\n")
                .filter(line => line.trim() !== "")
                .map((line, index) => (

                  <li key={index}>

                    {line
                      .replace(/^•\s*/, "")
                      .replace(/^-+\s*/, "")
                      .trim()}

                  </li>

                ))}

            </ul>

          </div>

        </section>

      )}

    </>

  );

}

export default ScanHistory;