import { useEffect } from "react";

export default function CoverLetterModal({ letter, onClose }) {
  // Close on ESC key
  useEffect(() => {
    const handleEsc = (e) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", handleEsc);
    return () => window.removeEventListener("keydown", handleEsc);
  }, [onClose]);

  if (!letter) return null;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-40 backdrop-blur-sm transition-opacity duration-300"
      onClick={onClose} // close if click outside modal
    >
      <div
        className="bg-white rounded-xl shadow-xl max-w-3xl w-11/12 md:w-full p-6 relative transform transition-transform duration-300 scale-95 animate-scaleIn"
        onClick={(e) => e.stopPropagation()} // prevent closing when clicking inside
      >
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-gray-500 hover:text-gray-800 text-2xl font-bold"
        >
          &times;
        </button>

        <h2 className="text-2xl font-semibold text-indigo-700 mb-4">Cover Letter</h2>

        <div className="max-h-[60vh] overflow-y-auto p-2 border rounded">
          <pre className="whitespace-pre-wrap text-gray-800 leading-relaxed">{letter}</pre>
        </div>

        <div className="mt-4 flex flex-wrap gap-3">
          <button
            onClick={() => navigator.clipboard.writeText(letter)}
            className="px-4 py-2 bg-indigo-600 text-white rounded hover:bg-indigo-700 text-sm transition"
          >
            Copy
          </button>
          <button
            onClick={() => alert("Download feature coming soon!")}
            className="px-4 py-2 border border-indigo-600 text-indigo-600 rounded hover:bg-indigo-50 text-sm transition"
          >
            Download
          </button>
        </div>
      </div>
    </div>
  );
}
