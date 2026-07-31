import "../App.css";

import {
  FaBug,
  FaShieldAlt,
  FaRobot,
  FaDatabase,
  FaReact,
  FaPython,
  FaGithub
} from "react-icons/fa";

import {
  SiFastapi,
  SiLanggraph,
  SiSqlite
} from "react-icons/si";

function About() {

  return (

    <>

      <header className="header">

        <h1>About Dynamic Bug Bounty Hunter</h1>

        <p>

          AI Powered Vulnerability Assessment Platform

        </p>

      </header>

      <div className="about-container">

        <section className="about-card">

          <h2>Project Description</h2>

          <p>

            Dynamic Bug Bounty Hunter is an AI-powered web security platform
            that automatically scans target applications using multiple attack
            techniques. The system performs intelligent vulnerability detection,
            AI-based risk analysis, and generates security patch recommendations
            along with downloadable PDF reports.

          </p>

        </section>

        <section className="about-card">

          <h2>Key Features</h2>

          <ul>

            <li>AI Powered Vulnerability Scanning</li>

            <li>Multiple Attack Modules</li>

            <li>SQL Injection Detection</li>

            <li>Cross Site Scripting (XSS)</li>

            <li>Prompt Injection Detection</li>

            <li>Command Injection Detection</li>

            <li>SSRF Detection</li>

            <li>Local File Inclusion Detection</li>

            <li>Fuzz Testing</li>

            <li>AI Risk Analysis</li>

            <li>Patch Recommendation Generator</li>

            <li>Interactive Dashboard</li>

            <li>Downloadable PDF Reports</li>

            <li>Scan History Management</li>

          </ul>

        </section>

        <section className="about-card">

          <h2>Technologies Used</h2>

          <div className="tech-grid">

            <div className="tech-item">

              <FaReact />

              <span>React.js</span>

            </div>

            <div className="tech-item">

              <SiFastapi />

              <span>FastAPI</span>

            </div>

            <div className="tech-item">

              <FaPython />

              <span>Python</span>

            </div>

            <div className="tech-item">

              <SiLanggraph />

              <span>LangGraph</span>

            </div>

            <div className="tech-item">

              <FaDatabase />

              <span>SQLAlchemy</span>

            </div>

            <div className="tech-item">

              <SiSqlite />

              <span>SQLite</span>

            </div>

            <div className="tech-item">

              <FaRobot />

              <span>Gemini AI</span>

            </div>

            <div className="tech-item">

              <FaGithub />

              <span>GitHub</span>

            </div>

          </div>

        </section>

        <section className="about-card">

          <h2>Project Workflow</h2>

          <ol>

            <li>Enter Target URL</li>

            <li>Select Attack Type</li>

            <li>Attacker AI Generates Payloads</li>

            <li>Scanner Executes Security Tests</li>

            <li>Defender AI Analyses Results</li>

            <li>Risk Analyzer Calculates Severity</li>

            <li>Patch Generator Creates Fixes</li>

            <li>Generate Professional PDF Report</li>

          </ol>

        </section>

        <section className="about-card">

          <h2>Version</h2>

          <p>

            Version : <strong>1.0.0</strong>

          </p>

          <p>

            Status : <strong>Development Phase</strong>

          </p>

        </section>

        <section className="about-card">

          <h2>Developer</h2>

          <p>

            <strong>Purva Kapadia</strong>

          </p>

          <p>

            Final Year Project

          </p>

          <p>

            Dynamic Bug Bounty Hunter

          </p>

        </section>

      </div>

    </>

  );

}

export default About;