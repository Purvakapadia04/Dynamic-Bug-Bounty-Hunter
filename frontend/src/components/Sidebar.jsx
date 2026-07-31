import { NavLink } from "react-router-dom";

import {
    FaHome,
    FaShieldAlt,
    FaFileAlt,
    FaHistory,
    FaInfoCircle
} from "react-icons/fa";

import "./Sidebar.css";

function Sidebar() {

    return (

        <div className="sidebar">

            <nav>

                <NavLink
                    to="/"
                    className={({ isActive }) =>
                        isActive ? "nav-link active" : "nav-link"
                    }
                >
                    <FaHome />
                    <span>Dashboard</span>
                </NavLink>

                <NavLink
                    to="/new-scan"
                    className={({ isActive }) =>
                        isActive ? "nav-link active" : "nav-link"
                    }
                >
                    <FaShieldAlt />
                    <span>New Scan</span>
                </NavLink>

                <NavLink
                    to="/reports"
                    className={({ isActive }) =>
                        isActive ? "nav-link active" : "nav-link"
                    }
                >
                    <FaFileAlt />
                    <span>Reports</span>
                </NavLink>

                <NavLink
                    to="/history"
                    className={({ isActive }) =>
                        isActive ? "nav-link active" : "nav-link"
                    }
                >
                    <FaHistory />
                    <span>Scan History</span>
                </NavLink>

                <NavLink
                    to="/about"
                    className={({ isActive }) =>
                        isActive ? "nav-link active" : "nav-link"
                    }
                >
                    <FaInfoCircle />
                    <span>About</span>
                </NavLink>

            </nav>

        </div>

    );

}

export default Sidebar;