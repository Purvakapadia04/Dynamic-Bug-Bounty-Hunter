import "../App.css";
import { useEffect, useState } from "react";
import api, { deleteScan } from "../services/api";


import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid
} from "recharts";

function Dashboard() {

  const [scans, setScans] = useState([]);
  const [selectedScan, setSelectedScan] = useState(null);

  const [search, setSearch] = useState("");
  const [riskFilter, setRiskFilter] = useState("All");
  const [attackFilter, setAttackFilter] = useState("All");
  const [sortBy, setSortBy] = useState("Newest");

  const handleDelete = async (scanId) => {

    const confirmDelete = window.confirm(
      "Are you sure you want to delete this scan?"
    );

    if (!confirmDelete) return;

    try {

      await deleteScan(scanId);

      const updatedScans = scans.filter(
        (scan) => scan.id !== scanId
      );

      setScans(updatedScans);

      if (selectedScan?.id === scanId) {

        if (updatedScans.length > 0) {

          setSelectedScan(updatedScans[0]);

        } else {

          setSelectedScan(null);

        }

      }

      alert("Scan deleted successfully.");

    } catch (error) {

      console.error(error);

      alert("Unable to delete scan.");

    }

  };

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

    } catch (error) {

      console.log(error);

    }

  };

  const filteredScans = [...scans]
    .sort((a, b) => {

      if (sortBy === "Newest") {
        return b.id - a.id;
      }

      if (sortBy === "Oldest") {
        return a.id - b.id;
      }

      const riskOrder = {
        Critical: 4,
        High: 3,
        Medium: 2,
        Low: 1
      };

      const riskA =
        riskOrder[
          a.risk
            .replace(/\*\*/g, "")
            .replace(/\./g, "")
            .split("\n")[0]
            .trim()
        ] || 0;

      const riskB =
        riskOrder[
          b.risk
            .replace(/\*\*/g, "")
            .replace(/\./g, "")
            .split("\n")[0]
            .trim()
        ] || 0;

      if (sortBy === "Highest") {
        return riskB - riskA;
      }

      if (sortBy === "Lowest") {
        return riskA - riskB;
      }

      return 0;

    })
    .filter((scan) => {

      const matchSearch =
        scan.target.toLowerCase().includes(search.toLowerCase());

      const matchRisk =
        riskFilter === "All" ||
        scan.risk.includes(riskFilter);

      const matchAttack =
        attackFilter === "All" ||
        scan.attack_type === attackFilter;

      return matchSearch && matchRisk && matchAttack;

    });

  const riskData = [
    {
      name: "Critical",
      value: scans.filter(scan =>
        scan.risk.includes("Critical")
      ).length
    },
    {
      name: "High",
      value: scans.filter(scan =>
        scan.risk.includes("High")
      ).length
    },
    {
      name: "Medium",
      value: scans.filter(scan =>
        scan.risk.includes("Medium")
      ).length
    },
    {
      name: "Low",
      value: scans.filter(scan =>
        scan.risk.includes("Low")
      ).length
    }
  ];

  const COLORS = [
    "#C62828",
    "#EF6C00",
    "#1565C0",
    "#2E7D32"
  ];
const attackData = [

  {
    name: "SQL Injection",
    value: scans.filter(scan => scan.attack_type === "SQL Injection").length
  },

  {
    name: "XSS",
    value: scans.filter(scan => scan.attack_type === "XSS").length
  },

  {
    name: "Prompt Injection",
    value: scans.filter(scan => scan.attack_type === "Prompt Injection").length
  },

  {
    name: "Command Injection",
    value: scans.filter(scan => scan.attack_type === "Command Injection").length
  },

  {
    name: "Fuzzing",
    value: scans.filter(scan => scan.attack_type === "Fuzzing").length
  }

];


  return (
  <>

    <header className="header">
      <h1>Dynamic Bug Bounty Hunter</h1>
      <p>AI Powered Vulnerability Assessment Platform</p>
    </header>

    <section className="cards">

      <div className="card">
        <h2>Total Scans</h2>
        <h1>{scans.length}</h1>
      </div>

      <div className="card critical">
        <h2>Critical</h2>
        <h1>{scans.filter(scan => scan.risk.includes("Critical")).length}</h1>
      </div>

      <div className="card high">
        <h2>High</h2>
        <h1>{scans.filter(scan => scan.risk.includes("High")).length}</h1>
      </div>

      <div className="card medium">
        <h2>Medium</h2>
        <h1>{scans.filter(scan => scan.risk.includes("Medium")).length}</h1>
      </div>

      <div className="card low">
        <h2>Low</h2>
        <h1>{scans.filter(scan => scan.risk.includes("Low")).length}</h1>
      </div>

    </section>

    <section className="dashboard-overview">

  <div className="chart-card">

    <h2>Risk Distribution</h2>

    <ResponsiveContainer
      width="100%"
      height={300}
    >

      <PieChart>

        <Pie
          data={riskData}
          cx="50%"
          cy="50%"
          outerRadius={90}
          dataKey="value"
          label
        >

          {riskData.map((entry,index)=>(

            <Cell
              key={index}
              fill={COLORS[index]}
            />

          ))}

        </Pie>

        <Tooltip />

        <Legend />

      </PieChart>

    </ResponsiveContainer>

  </div>

  <div className="summary-card">

  <h2>Scan Summary</h2>

  <ResponsiveContainer
    width="100%"
    height={300}
  >

    <BarChart data={attackData}>

      <CartesianGrid strokeDasharray="3 3" />

      <XAxis
        dataKey="name"
        tick={{ fontSize: 13 }}
      />

      <YAxis />

      <Tooltip />

      <Bar
        dataKey="value"
        fill="#1565C0"
        radius={[8, 8, 0, 0]}
      />

    </BarChart>

  </ResponsiveContainer>

</div>
</section>
      
    <section className="table-section">

  <div className="table-header">

    <h2>Recent Security Scans</h2>

    <div className="filters">

      <input
        type="text"
        placeholder="Search Target..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="search-box"
      />

      <select
        value={riskFilter}
        onChange={(e) => setRiskFilter(e.target.value)}
        className="filter-box"
      >
        <option value="All">All Risks</option>
        <option value="Critical">Critical</option>
        <option value="High">High</option>
        <option value="Medium">Medium</option>
        <option value="Low">Low</option>
      </select>

      <select
        value={attackFilter}
        onChange={(e) => setAttackFilter(e.target.value)}
        className="filter-box"
      >
        <option value="All">All Attacks</option>
        <option value="SQL Injection">SQL Injection</option>
        <option value="XSS">XSS</option>
        <option value="Prompt Injection">Prompt Injection</option>
        <option value="Command Injection">Command Injection</option>
        <option value="SSRF">SSRF</option>
        <option value="Local File Inclusion">Local File Inclusion</option>
        <option value="Fuzzing">Fuzzing</option>
      </select>

      <select
        value={sortBy}
        onChange={(e) => setSortBy(e.target.value)}
        className="filter-box"
      >
        <option value="Newest">Newest First</option>
        <option value="Oldest">Oldest First</option>
        <option value="Highest">Highest Risk</option>
        <option value="Lowest">Lowest Risk</option>
      </select>

    </div>

  </div>

  <table>

    <thead>

      <tr>

        <th>ID</th>
        <th>Target</th>
        <th>Attack</th>
        <th>Risk</th>
        <th>Status</th>
        <th>Action</th>

      </tr>

    </thead>

    <tbody>

      {filteredScans.slice(0,8).map((scan)=>(

        <tr
          key={scan.id}
          onClick={()=>setSelectedScan(scan)}
        >

          <td>{scan.id}</td>

          <td>{scan.target}</td>

          <td>{scan.attack_type}</td>

          <td>

    {scan.risk.split("\n")[0]}

</td>

          <td>

    <span className="status-badge completed">

        Completed

    </span>

</td>

<td>

    <button
        className="delete-btn"
        onClick={(e)=>{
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

</section>   



  </>
);

} 
export default Dashboard;