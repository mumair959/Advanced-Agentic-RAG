import { useState } from "react";
import { login } from "../api";

export default function Login({ setToken }) {
  const [email, setEmail] = useState("admin@test.com");
  const [password, setPassword] = useState("123456");

  const handleLogin = async () => {
    const token = await login(email, password);
    setToken(token);
  };

  return (
    <div className="login">
      <h2>Login</h2>

      <input value={email} onChange={(e) => setEmail(e.target.value)} />
      <input value={password} onChange={(e) => setPassword(e.target.value)} />

      <button onClick={handleLogin}>Login</button>
    </div>
  );
}