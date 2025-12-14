import { useParams } from "react-router-dom";

function PostDetail() {
  const { id } = useParams();

  return (
    <div>
      <h2>Post Detail</h2>
      <p>Post ID: {id}</p>
    </div>
  );
}

export default PostDetail;
