function ImageUploadBox({ imageFile, setImageFile, previewUrl, setPreviewUrl }) {
  function handleImageChange(event) {
    const file = event.target.files[0];

    if (!file) return;

    if (!file.type.startsWith("image/")) {
      alert("Please upload a valid image file.");
      return;
    }

    setImageFile(file);
    setPreviewUrl(URL.createObjectURL(file));
  }

  function removeImage() {
    setImageFile(null);
    setPreviewUrl("");
  }

  return (
    <section className="card">
      <h2>1. Upload Math Problem</h2>
      <p className="helper-text">
        Upload or capture a clear photo of a printed or handwritten math problem.
      </p>

      <label className="upload-box">
        <input
          type="file"
          accept="image/png, image/jpeg, image/jpg"
          onChange={handleImageChange}
        />

        {!previewUrl ? (
          <div>
            <p className="upload-icon">＋</p>
            <p>Click to upload image</p>
            <span>PNG, JPG, or JPEG</span>
          </div>
        ) : (
          <img src={previewUrl} alt="Uploaded math problem" />
        )}
      </label>

      {imageFile && (
        <div className="file-row">
          <span>{imageFile.name}</span>
          <button type="button" className="secondary-btn" onClick={removeImage}>
            Remove
          </button>
        </div>
      )}
    </section>
  );
}

export default ImageUploadBox;