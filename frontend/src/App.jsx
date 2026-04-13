import { useState } from "react";
import Login from "./components/Login";
import Chat from "./components/Chat";
import "./styles.css";

export default function App() {
  const [token, setToken] = useState(null);

  return (
    <div>
      {!token ? <Login setToken={setToken} /> : <Chat token={token} />}
    </div>
  );
}