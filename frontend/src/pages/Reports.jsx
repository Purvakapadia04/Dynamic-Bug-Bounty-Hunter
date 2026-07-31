import "../App.css";
import { useEffect, useState } from "react";
import api from "../services/api";

function Reports() {

  const [reports, setReports] = useState([]);

  const [search, setSearch] = useState("");

  const [riskFilter, setRiskFilter] = useState("All");

  useEffect(() => {

    fetchReports();

  }, []);

  const fetchReports = async () => {

    try {

      const response = await api.get("/scans");

      setReports(response.data);

    } catch (error) {

      console.log(error);

    }

  };

  const filteredReports = reports.filter((report) => {

    const matchSearch =
      report.target.toLowerCase().includes(search.toLowerCase());

    const matchRisk =
      riskFilter === "All" ||
      report.risk.includes(riskFilter);

    return matchSearch && matchRisk;

  });

  return (

    <>

      <header className="header">

        <h1>Generated Reports</h1>

        <p>

          View, search and download all generated vulnerability reports.

        </p>

      </header>

      <div className="reports-container">

        <div className="table-header">

          <input
            type="text"
            placeholder="Search Target..."
            className="search-box"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />

          <select
            className="filter-box"
            value={riskFilter}
            onChange={(e) => setRiskFilter(e.target.value)}
          >

            <option value="All">All Risks</option>
            <option value="Critical">Critical</option>
            <option value="High">High</option>
            <option value="Medium">Medium</option>
            <option value="Low">Low</option>

          </select>

        </div>

        <table>

          <thead>

            <tr>

              <th>ID</th>

              <th>Target</th>

              <th>Attack Type</th>

              <th>Risk</th>

              <th>Status</th>

              <th>Download</th>

            </tr>

          </thead>

          <tbody>

            {filteredReports.length > 0 ? (

              filteredReports.map((report) => (

                <tr key={report.id}>

                  <td>{report.id}</td>

                  <td>{report.target}</td>

                  <td>{report.attack_type}</td>

                  <td>

                    {report.risk
                      .replace(/\*\*/g, "")
                      .replace(/\./g, "")
                      .split("\n")[0]
                      .trim()}

                  </td>

                  <td>

                    <span className="status-badge completed">

                      {report.status}

                    </span>

                  </td>

                  <td>

                    <button
                      className="report-btn"
                      onClick={() =>
                        window.open(
                          `http://127.0.0.1:8000/reports/pdf/${report.id}`,
                          "_blank"
                        )
                      }
                    >

                      Download PDF

                    </button>

                  </td>

                </tr>

              ))

            ) : (

              <tr>

                <td
                  colSpan="6"
                  style={{
                    textAlign: "center",
                    padding: "30px",
                    fontWeight: "bold",
                    color: "#777"
                  }}
                >

                  No reports found.

                </td>

              </tr>

            )}

          </tbody>

        </table>

      </div>

    </>

  );

}

export default Reports;