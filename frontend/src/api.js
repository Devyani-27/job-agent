import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000",
});

export const applyJobs = ({ resume, userProfile }) =>
  API.post("/apply", {
    resume: resume,          // ✅ string
    user_profile: userProfile, // ✅ matches backend
    user_id: 1
  });
