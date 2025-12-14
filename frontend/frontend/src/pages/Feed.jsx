import { useEffect, useState } from "react";
import API from "../api";
import PostCard from "../components/PostCard";
import { useNavigate } from "react-router-dom";

function Feed() {
  const [posts, setPosts] = useState([]);
  const navigate = useNavigate();
  const logout = () => {
  localStorage.clear();
  navigate("/");
};

  useEffect(() => {
    API.get("/feed").then((res) => setPosts(res.data));
  }, []);

  return (
    <div>
      <h2>Home Feed</h2>
            <button onClick={() => navigate("/create")}>
        ➕ Create Post
      </button>
      {posts.map((post) => (
        <PostCard key={post._id} post={post} />
      ))}
      <button onClick={logout}>Logout</button>

    </div>
  );
}

export default Feed;
