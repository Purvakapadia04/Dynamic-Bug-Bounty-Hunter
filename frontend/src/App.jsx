import { BrowserRouter, Routes, Route } from "react-router-dom";

import Layout from "./components/Layout";

import Dashboard from "./pages/Dashboard";
import NewScan from "./pages/NewScan";
import Reports from "./pages/Reports";
import ScanHistory from "./pages/ScanHistory";
import About from "./pages/About";

function App() {
  return (
    <BrowserRouter>

      <Layout>

        <Routes>

          <Route path="/" element={<Dashboard />} />

          <Route path="/new-scan" element={<NewScan />} />

          <Route path="/reports" element={<Reports />} />

          <Route path="/history" element={<ScanHistory />} />

          <Route path="/about" element={<About />} />

        </Routes>

      </Layout>

    </BrowserRouter>
  );
}

export default App;