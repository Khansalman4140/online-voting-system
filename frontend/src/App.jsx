import { useEffect, useState } from "react";

const API = "";

export default function App() {
  const [candidates, setCandidates] = useState([]);
  const [results, setResults] = useState(null);
  const [voterId, setVoterId] = useState("");
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function loadData() {
    setLoading(true);
    try {
      const [candidateResponse, resultResponse] = await Promise.all([
        fetch(`${API}/api/candidates`),
        fetch(`${API}/api/results`)
      ]);
      if (!candidateResponse.ok || !resultResponse.ok) {
        throw new Error("The application API returned an error.");
      }
      setCandidates(await candidateResponse.json());
      setResults(await resultResponse.json());
    } catch (error) {
      setMessage(`Could not load application data: ${error.message}`);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  async function vote(candidateId) {
    if (!voterId.trim()) {
      setMessage("Enter a demo voter ID before voting.");
      return;
    }

    setBusy(true);
    setMessage("");
    try {
      const response = await fetch(`${API}/api/votes`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          voter_id: voterId.trim(),
          candidate_id: candidateId
        })
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Vote failed.");
      setMessage(data.message);
      await loadData();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="page">
      <header className="hero">
        <span className="eyebrow">DEMO ELECTION · LEARNING PROJECT</span>
        <h1>Your voice.<br /><span>Your choice.</span></h1>
        <p>Choose a candidate and cast your demo vote. One vote is allowed per voter ID.</p>
      </header>

      <section className="notice">
        <strong>Demonstration only:</strong> voter IDs are not verified identities.
        Do not use this app for real elections.
      </section>

      <section className="panel voter-panel">
        <label htmlFor="voterId">Demo voter ID</label>
        <input
          id="voterId"
          value={voterId}
          onChange={(event) => setVoterId(event.target.value)}
          placeholder="Example: voter-001"
          maxLength={100}
        />
        <small>Use the same ID again to see duplicate-vote protection.</small>
      </section>

      {message && <div className="message" role="status">{message}</div>}

      <section className="section-heading">
        <div>
          <span className="eyebrow">THE BALLOT</span>
          <h2>Meet the candidates</h2>
        </div>
        <span className="total">{results?.total_votes ?? 0} votes cast</span>
      </section>

      {loading ? <p className="muted">Loading candidates…</p> : (
        <section className="candidate-grid">
          {candidates.map((candidate, index) => (
            <article className="candidate-card" key={candidate.id}>
              <div className={`avatar avatar-${index % 3}`}>
                {candidate.name.split(" ").map((part) => part[0]).join("").slice(0, 2)}
              </div>
              <span className="party">{candidate.party}</span>
              <h3>{candidate.name}</h3>
              <p>{candidate.bio}</p>
              <button disabled={busy} onClick={() => vote(candidate.id)}>
                {busy ? "Please wait…" : "Vote for candidate"}
              </button>
            </article>
          ))}
        </section>
      )}

      <section className="results panel">
        <div className="section-heading">
          <div>
            <span className="eyebrow">LIVE DEMO TALLY</span>
            <h2>Election results</h2>
          </div>
          <button className="secondary" onClick={loadData}>Refresh</button>
        </div>
        {results?.results.map((item) => (
          <div className="result-row" key={item.candidate_id}>
            <div className="result-label">
              <strong>{item.name}</strong>
              <span>{item.votes} votes · {item.percentage}%</span>
            </div>
            <div className="bar"><span style={{ width: `${item.percentage}%` }} /></div>
          </div>
        ))}
      </section>

      <footer>Online Voting System · Full-stack DevOps learning project</footer>
    </main>
  );
}
