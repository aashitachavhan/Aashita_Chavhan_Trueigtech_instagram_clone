import { useState, useEffect } from "react";
import API from "../api";
import { useNavigate } from "react-router-dom";


function PostCard({ post }) {
  const [commentText, setCommentText] = useState("");
  const [comments, setComments] = useState([]);
  const navigate = useNavigate();


  const likePost = async () => {
    await API.post(`/like/${post._id}`);
  };

  const addComment = async () => {
    await API.post(`/comment/${post._id}`, {
      text: commentText,
    });
    setCommentText("");
    fetchComments();
  };

  const fetchComments = async () => {
    const res = await API.get(`/comments/${post._id}`);
    setComments(res.data);
  };

  useEffect(() => {
    fetchComments();
  }, []);

  return (
    <div style={{ border: "1px solid gray", padding: "10px", margin: "10px" }}>
      <p
  style={{ cursor: "pointer", fontWeight: "bold" }}
  onClick={() => navigate(`/profile/${post.user_id}`)}
>
  View Profile
</p>

      <img src={post.image_url} alt="" width="200" />
      <p>{post.caption}</p>

      <button onClick={likePost}>
        ❤️ {post.likes.length}
      </button>

      <div>
        <h4>Comments</h4>
        {comments.map((c) => (
          <p key={c._id}>{c.text}</p>
        ))}

        <input
          placeholder="Add comment"
          value={commentText}
          onChange={(e) => setCommentText(e.target.value)}
        />
        <button onClick={addComment}>Comment</button>
      </div>
    </div>
  );
}

export default PostCard;
