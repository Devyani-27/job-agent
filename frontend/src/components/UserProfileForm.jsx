import { useState } from "react";

export default function UserProfileForm({ onSave }) {
  const [form, setForm] = useState({
    name: "",
    role: "",
    experience: ""
  });

  const handleChange = (e) =>
    setForm({ ...form, [e.target.name]: e.target.value });

  const submit = () => onSave(form);

  return (
    <div className="bg-white p-6 rounded-xl shadow-md max-w-2xl mx-auto mb-6">
      <h2 className="text-lg font-semibold mb-4 text-indigo-700">
        Your Profile
      </h2>

      <input
        name="name"
        placeholder="Name"
        onChange={handleChange}
        className="w-full p-3 border rounded focus:outline-none focus:ring-2 focus:ring-indigo-400 mb-3"
      />

      <input
        name="role"
        placeholder="Target Role"
        onChange={handleChange}
        className="w-full p-3 border rounded focus:outline-none focus:ring-2 focus:ring-indigo-400 mb-3"
      />

      <input
        name="experience"
        placeholder="Experience (e.g. Fresher / 1–2 years)"
        onChange={handleChange}
        className="w-full p-3 border rounded focus:outline-none focus:ring-2 focus:ring-indigo-400 mb-4"
      />

      <button
        onClick={submit}
        className="w-full bg-indigo-600 hover:bg-indigo-700 text-white py-2 rounded transition"
      >
        Save Profile
      </button>
    </div>
  );
}
