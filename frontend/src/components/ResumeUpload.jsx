import { useState } from "react";
import { applyJobs } from "../api";

export default function ResumeUpload({ setResults, userProfile }) {
  const [resume, setResume] = useState("");
  const [loading, setLoading] = useState(false);

  const submit = async () => {
    if (!resume.trim()) {
      alert("Please paste your resume text.");
      return;
    }

    if (!userProfile?.name) {
      alert("Please save your profile first.");
      return;
    }

    setLoading(true);
    try {
      const res = await applyJobs({
        resume,
        userProfile,
      });

      console.log("Apply API response:", res.data);

      // ✅ CORRECT & FINAL
      setResults(res.data.results);

    } catch (err) {
      console.error(err);
      alert("Error running AI Agent");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card max-w-3xl mx-auto">
      <h2 className="text-lg font-semibold mb-2 text-indigo-700">
        Paste Your Resume
      </h2>

      <textarea
        rows={10}
        value={resume}
        onChange={(e) => setResume(e.target.value)}
        placeholder="Paste your resume text here..."
        disabled={loading}
      />

      <p className="text-sm text-gray-500 mb-3">
        The AI will analyze your resume and generate job matches with
        personalized cover letters.
      </p>

      <button onClick={submit} disabled={loading}>
        {loading ? "Running AI Agent..." : "Run AI Agent"}
      </button>
    </div>
  );
}
