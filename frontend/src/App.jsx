import { useState } from 'react'
import './App.css'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function App() {
  const [task, setTask] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const analyzeTask = async () => {
    if (!task.trim()) {
      setError('Please enter a task.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch(`${API_URL}/analyzer/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          task,
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          data.detail || 'Analyzer request failed.',
        )
      }

      setResult(data)
    } catch (err) {
      setError(
        err.message ||
          'Unable to connect to AI Nexus backend.',
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="header">
        <div>
          <p className="eyebrow">AI ANALYSIS PLATFORM</p>
          <h1>AI Nexus</h1>
          <p className="subtitle">
            Analyze prompts, estimate tokens, optimize tasks,
            and select the best AI model.
          </p>
        </div>

        <div className="status-badge">
          <span className="status-dot" />
          Backend Ready
        </div>
      </header>

      <main className="main-content">

        {/* ================================================= */}
        {/* 01 — TASK ANALYZER */}
        {/* ================================================= */}

        <section className="card execution-card">
          <div className="section-heading">
            <div>
              <p className="section-label">01</p>
              <h2>Analyze Task</h2>
            </div>
          </div>

          <label className="prompt-field">
            <span>Task / Prompt</span>

            <textarea
              value={task}
              onChange={(event) =>
                setTask(event.target.value)
              }
              placeholder="Enter the task you want AI Nexus to analyze..."
              rows={8}
            />
          </label>

          <div className="action-row">
            <button
              type="button"
              onClick={analyzeTask}
              disabled={loading}
            >
              {loading ? 'Analyzing...' : 'Analyze Task'}
            </button>

            {error && (
              <p className="error-message">
                {error}
              </p>
            )}
          </div>
        </section>

        {/* ================================================= */}
        {/* 02 — ANALYSIS */}
        {/* ================================================= */}

        <section className="card metrics-card">
          <div className="section-heading">
            <div>
              <p className="section-label">02</p>
              <h2>Task Analysis</h2>
            </div>

            {result && (
              <span className="result-status">
                Analysis Complete
              </span>
            )}
          </div>

          <div className="metrics-grid">
            <Metric
              label="Category"
              value={
                result?.analysis?.category ?? '—'
              }
            />

            <Metric
              label="Domain"
              value={
                result?.analysis?.domain ?? '—'
              }
            />

            <Metric
              label="Difficulty"
              value={
                result?.analysis?.difficulty ?? '—'
              }
            />

            <Metric
              label="Complexity"
              value={
                result?.complexity?.level ?? '—'
              }
            />

            <Metric
              label="Complexity Score"
              value={
                result?.complexity?.score ?? '—'
              }
            />

            <Metric
              label="Input Tokens"
              value={
                result?.tokens?.input ?? '—'
              }
            />

            <Metric
              label="Estimated Output"
              value={
                result?.tokens?.estimated_output ?? '—'
              }
            />

            <Metric
              label="Total Estimated Tokens"
              value={
                result?.tokens?.total ?? '—'
              }
            />

            <Metric
              label="Prompt Score"
              value={
                result?.prompt_score?.score ?? '—'
              }
            />
          </div>
        </section>

        {/* ================================================= */}
        {/* 03 — MODEL RECOMMENDATION */}
        {/* ================================================= */}

        <section className="card metrics-card">
          <div className="section-heading">
            <div>
              <p className="section-label">03</p>
              <h2>Model Recommendation</h2>
            </div>
          </div>

          <div className="metrics-grid">
            <Metric
              label="Best AI"
              value={
                result?.recommendation?.best_ai ?? '—'
              }
            />

            <Metric
              label="Recommended Model"
              value={
                result?.decision?.recommended_model ?? '—'
              }
            />

            <Metric
              label="Confidence"
              value={
                result?.decision?.confidence != null
                  ? `${result.decision.confidence}%`
                  : '—'
              }
            />

            <Metric
              label="Estimated Cost"
              value={
                result?.decision?.estimated_cost ?? '—'
              }
            />

            <Metric
              label="Estimated Speed"
              value={
                result?.decision?.estimated_speed ?? '—'
              }
            />

            <Metric
              label="Provider"
              value={
                result?.provider?.provider ?? '—'
              }
            />
          </div>

          {result?.decision?.reason && (
            <div className="response-box">
              <p>
                {result.decision.reason}
              </p>
            </div>
          )}
        </section>

        {/* ================================================= */}
        {/* 04 — TOKEN OPTIMIZATION */}
        {/* ================================================= */}

        <section className="card metrics-card">
          <div className="section-heading">
            <div>
              <p className="section-label">04</p>
              <h2>Token Optimization</h2>
            </div>
          </div>

          <div className="metrics-grid">
            <Metric
              label="Tokens Before"
              value={
                result?.prompt_evolution?.original_tokens ??
                result?.tokens?.input ??
                '—'
              }
            />

            <Metric
              label="Tokens After"
              value={
                result?.prompt_evolution?.optimized_tokens ??
                result?.tokens?.input ??
                '—'
              }
            />

            <Metric
              label="Tokens Saved"
              value={
                result?.token_saving?.saved_tokens ?? '—'
              }
            />

            <Metric
              label="Saving"
              value={
                result?.token_saving?.saving_percent != null
                  ? `${result.token_saving.saving_percent}%`
                  : '—'
              }
            />

            <Metric
              label="Optimization Quality"
              value={
                result?.optimization_quality?.score != null
                  ? `${result.optimization_quality.score}%`
                  : '—'
              }
            />

            <Metric
              label="Quality Score"
              value={
                result?.quality_estimator?.quality_score ??
                '—'
              }
            />
          </div>
        </section>

        {/* ================================================= */}
        {/* 05 — OPTIMIZED PROMPT */}
        {/* ================================================= */}

        <section className="card response-card">
          <div className="section-heading">
            <div>
              <p className="section-label">05</p>
              <h2>Optimized Prompt</h2>
            </div>
          </div>

          <div className="response-box">
            {result?.optimized_prompt ? (
              <p>{result.optimized_prompt}</p>
            ) : (
              <p className="placeholder">
                The optimized prompt will appear here
                after analysis.
              </p>
            )}
          </div>
        </section>

        {/* ================================================= */}
        {/* 06 — PROMPT STRATEGY */}
        {/* ================================================= */}

        <section className="card response-card">
          <div className="section-heading">
            <div>
              <p className="section-label">06</p>
              <h2>Prompt Strategy</h2>
            </div>
          </div>

          <div className="metrics-grid">
            <Metric
              label="Technique"
              value={
                result?.prompt_strategy?.technique ?? '—'
              }
            />

            <Metric
              label="Prompt Quality"
              value={
                result?.prompt_score?.score != null
                  ? `${result.prompt_score.score}/100`
                  : '—'
              }
            />

            <Metric
              label="Response Quality"
              value={
                result?.quality_estimator?.quality_score ??
                '—'
              }
            />
          </div>

          {result?.prompt_strategy?.reason && (
            <div className="response-box">
              <p>
                {result.prompt_strategy.reason}
              </p>
            </div>
          )}
        </section>

        {/* ================================================= */}
        {/* 07 — AI EXECUTION */}
        {/* ================================================= */}

        <section className="card metrics-card">
          <div className="section-heading">
            <div>
              <p className="section-label">07</p>
              <h2>AI Execution</h2>
            </div>

            {result?.ai_execution?.status && (
              <span
                className={`result-status ${result.ai_execution.status}`}
              >
                {result.ai_execution.status}
              </span>
            )}
          </div>

          <div className="metrics-grid">
            <Metric
              label="Provider"
              value={
                result?.ai_execution?.provider ?? '—'
              }
            />

            <Metric
              label="Model"
              value={
                result?.ai_execution?.model ?? '—'
              }
            />

            <Metric
              label="Status"
              value={
                result?.ai_execution?.status ?? '—'
              }
            />

            <Metric
              label="Input Tokens"
              value={
                result?.ai_execution?.input_tokens ?? '—'
              }
            />

            <Metric
              label="Output Tokens"
              value={
                result?.ai_execution?.output_tokens ?? '—'
              }
            />

            <Metric
              label="Total Tokens"
              value={
                result?.ai_execution?.total_tokens ?? '—'
              }
            />

            <Metric
              label="Execution Cost"
              value={
                result?.ai_execution?.estimated_cost != null
                  ? `$${Number(
                      result.ai_execution.estimated_cost,
                    ).toFixed(6)}`
                  : '—'
              }
            />

            <Metric
              label="Execution Time"
              value={
                result?.ai_execution?.execution_time_ms != null
                  ? `${Number(
                      result.ai_execution.execution_time_ms,
                    ).toFixed(2)} ms`
                  : '—'
              }
            />
          </div>

          {result?.ai_execution?.status === 'failed' && (
  <div className="backend-error">

    <strong>
      {result.ai_execution.error_category
        ? result.ai_execution.error_category
            .replace(/_/g, ' ')
            .replace(/\b\w/g, (char) =>
              char.toUpperCase()
            )
        : 'Execution Error'}
    </strong>

    <p>
      {result.ai_execution.user_message ||
        'The AI provider could not complete the request.'}
    </p>

    {result.ai_execution.error_message && (
      <details>
        <summary>Technical Details</summary>

        <p>
          {result.ai_execution.error_message}
        </p>
      </details>
    )}

  </div>
)}
        </section>

      </main>

      <footer>
        <span>AI Nexus</span>
        <span>
          Prompt Intelligence &amp; AI Analysis
        </span>
      </footer>
    </div>
  )
}

function Metric({ label, value }) {
  return (
    <div className="metric">
      <span>{label}</span>
      <strong>{value}</strong>
    </div>
  )
}

export default App