import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [prompt, setPrompt] = useState("");
  const [generatedHTML, setGeneratedHTML] = useState("");
  const [loading, setLoading] = useState(false);

  const generateWebsite = async () => {
    setLoading(true);
    try {
      const response = await axios.post("http://127.0.0.1:8000/generate-website", {
        prompt: prompt,
      });

      console.log("SERVER RESPONSE:", response.data);

      setGeneratedHTML(response.data.html); // correct
    } catch (error) {
      alert("Error generating website");
      console.error(error);
    }
    setLoading(false);
  };

  const downloadHTML = () => {
    const blob = new Blob([generatedHTML], { type: "text/html" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "generated_site.html";
    a.click();
  };

  return (
    <div className="container">
      <h1>🚀 Prompt2Site – AI Website Generator</h1>

      <textarea
        placeholder="Describe the website you want..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <div className="buttons">
        <button onClick={generateWebsite} disabled={loading}>
          {loading ? "Generating..." : "Generate Website"}
        </button>
        <button onClick={downloadHTML}>Download HTML</button>
      </div>

      <h2>Live Preview</h2>

      <iframe
        title="preview"
        style={{ width: "100%", height: "600px", borderRadius: "12px" }}
        srcDoc={generatedHTML}
      />
    </div>
  );
}

export default App;
