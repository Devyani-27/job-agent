export default function JobResults({ results }) {
  // ✅ HARD SAFETY CHECK
  if (!Array.isArray(results)) {
    return (
      <p className="text-center text-gray-500 mt-8">
        No job matches yet. Upload your resume to get started.
      </p>
    );
  }

  if (results.length === 0) {
    return (
      <p className="text-center text-gray-500 mt-8">
        No job matches yet. Upload your resume to get started.
      </p>
    );
  }

  return (
    <div className="mt-10 space-y-6 max-w-3xl mx-auto">
      {results.map((r, i) => (
        <div
          key={i}
          className="job-result animate-scaleIn"
        >
          <h3 className="text-xl font-semibold text-indigo-700">
            {r.job_title}
          </h3>

          <p className="text-sm text-gray-600 mt-1">
            <b>Match Score:</b>{" "}
            <span className="font-medium">{r.score}%</span>
          </p>

          <hr className="my-4" />

          <div className="cover-letter">
            <div className="cover-letter-header">
              Cover Letter
            </div>

            <div className="cover-letter-body">
              {r.cover_letter}
            </div>

            <div className="cover-letter-signature">
              {r.cover_letter?.split("\n").pop()}
            </div>
          </div>

          <div className="mt-4">
            <button
              onClick={() =>
                navigator.clipboard.writeText(r.cover_letter)
              }
              className="copy-btn"
            >
              Copy Cover Letter
            </button>
          </div>
        </div>
      ))}
    </div>
  );
}
