import { useState } from "react";
import Header from "./components/Header";
import ResumeUpload from "./components/ResumeUpload";
import JobResults from "./components/JobResults";
import UserProfileForm from "./components/UserProfileForm";
import CoverLetterModal from "./components/CoverLetterModal";
import "./App.css";

function App() {
  const [jobs, setJobs] = useState([]);
  const [userProfile, setUserProfile] = useState(null);
  const [selectedLetter, setSelectedLetter] = useState(null);

  return (
    <div className="app-wrapper">
      <div className="app-container">
        <Header />

        <UserProfileForm onSave={setUserProfile} />

        <ResumeUpload
          setResults={setJobs}
          userProfile={userProfile}
        />

        <JobResults
          results={jobs}
          onViewLetter={setSelectedLetter}
        />

        <CoverLetterModal
          letter={selectedLetter}
          onClose={() => setSelectedLetter(null)}
        />
      </div>
    </div>
  );
}

export default App;
