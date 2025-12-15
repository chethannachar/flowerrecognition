import { useState } from "react";
import "./App.css";

function App() {
  const [image, setImage] = useState(null);
  const [result, setResult] = useState(null);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    setImage(file);
    setResult(null); // Clear result on new file selection
  };

  const handleUpload = async () => {
    if (!image) return;

    const formData = new FormData();
    formData.append("file", image);

    const response = await fetch("http://localhost:8000/predict", {
      method: "POST",
      body: formData,
    });

    const data = await response.json();
    data.flower = data.flower.toUpperCase(); // Convert to uppercase
    setResult(data);
  };

  return (
    <div className="container">
      <h1 className="title">🌼 Flower Classifier</h1>

      <div className="image-result-section">

        {/* LEFT — FIXED SIZE IMAGE CONTAINER */}
        <div className={`image-box ${image ? "has-image" : ""}`}>
          {image && (
            <img
              src={URL.createObjectURL(image)}
              alt=""
              className="preview"
            />
          )}
        </div>

        {/* MIDDLE — BUTTON COLUMN */}
        <div className="button-column">
          <label className="btn choose-btn">
            Choose File
            <input type="file" accept="image/*" onChange={handleFileChange} />
          </label>

          <button onClick={handleUpload} className="btn predict-btn">
            Predict
          </button>
        </div>

        {/* RIGHT — RESULT */}
        {result && (
          <div className="result">
            <div>
              <h3 className="result-label">Predicted Flower</h3>
              <h2>{result.flower}</h2>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
