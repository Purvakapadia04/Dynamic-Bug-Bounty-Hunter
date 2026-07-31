import axios from "axios";

const api = axios.create({

    baseURL: "http://127.0.0.1:8000",

});

// -------------------------------
// Get All Scans
// -------------------------------

export const getScans = async () => {

    const response = await api.get("/scans");

    return response.data;

};

// -------------------------------
// Delete Scan
// -------------------------------

export const deleteScan = async (scanId) => {

    const response = await api.delete(`/scan/${scanId}`);

    return response.data;

};

export default api;