
import { useMemo, useState } from "react";
import {
  Activity,
  ArrowUpRight,
  BarChart3,
  Bot,
  Database,
  History,
  LoaderCircle,
  MessageSquare,
  Send,
  Sparkles,
  Table2,
  Zap,
} from "lucide-react";
import {
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
} from "recharts";
import { askQueryPilot } from "./services/api";
import "./App.css";

const suggestions = [
  "Who are the top 5 employees by total sales?",
  "How many customers are in my database?",
  "Show the top 5 products by sales",
];

function App() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const chartData = useMemo(() => {
    if (!result?.data?.rows?.length) return null;

    const columns = result.data.columns;
    const numericColumn = columns.find((column) =>
      result.data.rows.some(
        (row) =>
          row[column] !== null &&
          row[column] !== "" &&
          Number.isFinite(Number(row[column]))
      )
    );

    const labelColumn = columns.find(
      (column) => column !== numericColumn
    );

    if (!numericColumn || !labelColumn) return null;

    return {
      label: labelColumn,
      value: numericColumn,
      rows: result.data.rows
        .filter((row) => Number.isFinite(Number(row[numericColumn])))
        .slice(0, 20)
        .map((row) => ({
          name: String(row[labelColumn] ?? "Unknown"),
          value: Number(row[numericColumn]),
        })),
    };
  }, [result]);

  async function handleAsk(value = question) {
    const trimmedQuestion = value.trim();
    if (!trimmedQuestion || loading) return;

    setQuestion(trimmedQuestion);
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const data = await askQueryPilot(trimmedQuestion);
      setResult(data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        err.message ||
        "Unable to connect to QueryPilot. Check that the API is running."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon"><Bot size={23} /></div>
          <div>
            <h2>QueryPilot</h2>
            <span>AI BUSINESS INTELLIGENCE</span>
          </div>
        </div>

        <div className="sidebar-section">
          <p className="section-label">WORKSPACE</p>
          <button className="nav-item active">
            <MessageSquare size={18} /> AI Query
          </button>
          <button className="nav-item" onClick={() => {
            setResult(null);
            setError("");
            setQuestion("");
          }}>
            <History size={18} /> New Query
          </button>
        </div>

        <div className="sidebar-bottom">
          <div className="connection-card">
            <span className="online-dot" />
            <div>
              <strong>QueryPilot API</strong>
              <p>Connected interface</p>
            </div>
          </div>
          <div className="sidebar-version">QUERY PILOT · MVP 1.0</div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace /</span>
            <strong> AI Analyst</strong>
          </div>
          <div className="topbar-right">
            <span className="status-pill"><span className="online-dot" /> AI ENGINE</span>
            <div className="avatar">Q</div>
          </div>
        </header>

        <section className="workspace">
          <div className="welcome">
            <div className="eyebrow"><Sparkles size={14} /> INTELLIGENT DATA ANALYSIS</div>
            <h1>Ask your data <span>anything.</span></h1>
            <p>Turn business questions into actionable insights using natural language.</p>
          </div>

          <section className="query-panel">
            <div className="query-heading">
              <div className="query-icon"><MessageSquare size={18} /></div>
              <div>
                <strong>Ask QueryPilot</strong>
                <p>What would you like to know about your business?</p>
              </div>
            </div>

            <form
              className="query-form"
              onSubmit={(event) => {
                event.preventDefault();
                handleAsk();
              }}
            >
              <textarea
                value={question}
                onChange={(event) => setQuestion(event.target.value)}
                placeholder="e.g. Who are the top 5 employees by total sales?"
                rows={2}
                disabled={loading}
              />
              <div className="query-footer">
                <span><Zap size={14} /> Natural language · MySQL analytics</span>
                <button type="submit" disabled={loading || !question.trim()}>
                  {loading ? (
                    <><LoaderCircle className="spin" size={17} /> Analyzing</>
                  ) : (
                    <>Ask QueryPilot <Send size={16} /></>
                  )}
                </button>
              </div>
            </form>

            <div className="suggestions">
              <span>TRY ASKING</span>
              {suggestions.map((item) => (
                <button key={item} onClick={() => {
                  setQuestion(item);
                  handleAsk(item);
                }} disabled={loading}>
                  {item}
                </button>
              ))}
            </div>
          </section>

          {loading && (
            <div className="loading-panel">
              <div className="loading-icon"><LoaderCircle className="spin" size={25} /></div>
              <strong>Analyzing your data</strong>
              <p>Generating query, validating and retrieving insights...</p>
            </div>
          )}

          {error && (
            <div className="error-panel">
              <strong>Something went wrong</strong>
              <p>{error}</p>
              <button onClick={() => handleAsk()}>Try again</button>
            </div>
          )}

          {result && (
            <section className="results-section">
              <div className="results-heading">
                <div>
                  <div className="eyebrow"><Sparkles size={14} /> QUERY RESULTS</div>
                  <h2>Here's what I found</h2>
                  <p className="question-label">{result.question}</p>
                </div>
                <span className="success-pill"><span className="online-dot" /> SUCCESS</span>
              </div>

              <div className="metrics-grid">
                <div className="metric-card">
                  <div className="metric-top"><span>Rows returned</span><Table2 size={17} /></div>
                  <strong>{result.data?.row_count ?? 0}</strong>
                  <small>Records retrieved</small>
                </div>
                <div className="metric-card">
                  <div className="metric-top"><span>Data columns</span><Database size={17} /></div>
                  <strong>{result.data?.columns?.length ?? 0}</strong>
                  <small>Fields analyzed</small>
                </div>
                <div className="metric-card">
                  <div className="metric-top"><span>Query status</span><Activity size={17} /></div>
                  <strong className="metric-success">Complete</strong>
                  <small>Analysis generated</small>
                </div>
              </div>

              <div className="answer-card">
                <div className="card-heading">
                  <div className="heading-icon"><Bot size={18} /></div>
                  <div><strong>AI Business Insights</strong><p>Generated from database results</p></div>
                  <span className="ai-tag">AI GENERATED</span>
                </div>
                <div className="answer-text">{result.answer}</div>
              </div>

              {chartData?.rows?.length > 0 && (
                <div className="data-card">
                  <div className="card-heading">
                    <div className="heading-icon"><BarChart3 size={18} /></div>
                    <div><strong>Data visualization</strong><p>{chartData.value} by {chartData.label}</p></div>
                  </div>
                  <div className="chart-container">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart data={chartData.rows} margin={{ top: 12, right: 10, left: 0, bottom: 55 }}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#293343" vertical={false} />
                        <XAxis
                          dataKey="name"
                          stroke="#8995a8"
                          tick={{ fill: "#aab4c4", fontSize: 11 }}
                          angle={-25}
                          textAnchor="end"
                          interval={0}
                        />
                        <YAxis stroke="#8995a8" tick={{ fill: "#aab4c4", fontSize: 11 }} />
                        <Tooltip
                          contentStyle={{
                            background: "#151d2a",
                            border: "1px solid #344154",
                            borderRadius: 10,
                            color: "#fff",
                          }}
                        />
                        <Bar dataKey="value" fill="#8b7cff" radius={[5, 5, 0, 0]} />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              )}

              <div className="data-card">
                <div className="card-heading">
                  <div className="heading-icon"><Table2 size={18} /></div>
                  <div><strong>Query data</strong><p>Structured database results</p></div>
                  <span className="row-tag">{result.data?.row_count ?? 0} ROWS</span>
                </div>

                {result.data?.rows?.length > 0 ? (
                  <div className="table-scroll">
                    <table>
                      <thead>
                        <tr>
                          {result.data.columns.map((column) => (
                            <th key={column}>{column.replaceAll("_", " ")}</th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {result.data.rows.map((row, index) => (
                          <tr key={index}>
                            {result.data.columns.map((column) => (
                              <td key={column}>{String(row[column] ?? "—")}</td>
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                ) : (
                  <p className="empty-data">No matching records found.</p>
                )}
                {result.data?.truncated && (
                  <p className="table-note">Showing the first 100 records. Results may be truncated.</p>
                )}
              </div>
            </section>
          )}

          {!result && !loading && !error && (
            <div className="empty-state">
              <div className="empty-icon"><BarChart3 size={25} /></div>
              <strong>Your insights will appear here</strong>
              <p>Ask a question above to start exploring your business data.</p>
            </div>
          )}

          <footer className="footer">
            <span>QUERY PILOT AI</span>
            <span>Powered by FastAPI · Ollama · MySQL</span>
          </footer>
        </section>
      </main>
    </div>
  );
}

export default App;
