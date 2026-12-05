import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000",
  timeout: 180000,
});

export async function askQueryPilot(question) {
  const response = await API.post("/ask", { question });
  return response.data;
}
