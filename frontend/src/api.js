import axios from "axios";

const API = "http://127.0.0.1:8000";

export const login = async (email, password) => {
  const res = await axios.post(`${API}/login`, { email, password });
  return res.data.access_token;
};

export const askQuestionStream = async (question, token, onChunk) => {
  const res = await fetch(`${API}/rag/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ question }),
  });

  const reader = res.body.getReader();
  const decoder = new TextDecoder("utf-8");

  let done = false;

  while (!done) {
    const { value, done: doneReading } = await reader.read();
    done = doneReading;

    const chunk = decoder.decode(value);
    onChunk(chunk);
  }
};