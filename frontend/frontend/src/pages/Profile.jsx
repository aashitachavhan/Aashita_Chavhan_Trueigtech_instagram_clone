import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import API from "../api";
import PostCard from "../components/PostCard";

function Profile() {
  const { id } = useParams();
  const [user, setUser] = useState(null);
  const [posts, setPosts] = useState([]);
  const [isFollowing, setIsFollowing] = useState(false);

  const currentUserId = localStorage.getItem("user_id"); // optional

  useEffect(() => {
    fetchUser();
    fetchPosts();
  }, []);

  const fetchUser = async () => {
    const res = await API.get(`/user/${id}`);
    setUser(res.data);
  };

  const fetchPosts = async () => {
    const res = await API.get(`/posts/user/${id}`);
    setPosts(res.data);
  };

  const followUser = async () => {
    await API.post(`/follow/${id}`);
    fetchUser();
    setIsFollowing(true);
  };

  const unfollowUser = async () => {
    await API.post(`/unfollow/${id}`);
    fetchUser();
    setIsFollowing(false);
  };

  if (!user) return <p>Loading...</p>;

  return (
    <div>
      <h2>{user.username}</h2>
      <p>Followers: {user.followers_count}</p>
      <p>Following: {user.following_count}</p>

      <button onClick={isFollowing ? unfollowUser : followUser}>
        {isFollowing ? "Unfollow" : "Follow"}
      </button>

      <h3>Posts</h3>
      {posts.map((post) => (
        <PostCard key={post._id} post={post} />
      ))}
    </div>
  );
}

export default Profile;
