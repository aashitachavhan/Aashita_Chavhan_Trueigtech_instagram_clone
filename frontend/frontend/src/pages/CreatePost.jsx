import { useState } from "react";
import API from "../api";
import { useNavigate } from "react-router-dom";

function CreatePost() {
  const [imageUrl, setImageUrl] = useState("");
  const [caption, setCaption] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async () => {
    try {
      await API.post("/posts", {
        image_url: imageUrl,
        caption: caption,
      });
      navigate("/feed");
    } catch (err) {
      alert("Error creating post");
    }
  };

  return (
    <div>
      <h2>Create Post</h2>

      <input
        placeholder="Image URL"
        value={imageUrl}
        onChange={(e) => setImageUrl(e.target.value)}
      />

      <input
        placeholder="Caption"
        value={caption}
        onChange={(e) => setCaption(e.target.value)}
      />

      <button onClick={handleSubmit}>Post</button>
    </div>
  );
}

export default CreatePost;
