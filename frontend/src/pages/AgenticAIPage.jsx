import { useState } from 'react'
import API from '../services/api'

function AgenticAIPage() {
  const [task, setTask] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!task.trim()) {
      setError('Please enter a task.')
      return
    }

    try {
      setLoading(true)
      setError('')
      setResult(null)

      const response = await API.post('/agentic-ai/run', {
        task: task
      })

      setResult(response.data)
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Unable to process the task.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-container">
      <h1>Agentic AI</h1>
      <p>Submit a task and let the AI classify and process it using LangGraph.</p>

      <section className="card">
        <h2>Run AI Agent</h2>

        <form onSubmit={handleSubmit}>
          <textarea
            rows="4"
            placeholder="Enter your task..."
            value={task}
            onChange={(e) => setTask(e.target.value)}
          />

          <button type="submit" disabled={loading}>
            {loading ? 'Processing...' : 'Run AI Agent'}
          </button>
        </form>
      </section>

      {error && (
        <section className="card">
          <p>{error}</p>
        </section>
      )}

      {result && (
        <section className="card">
          <h2>Execution Result</h2>

          <p><strong>Task:</strong> {result.task}</p>
          <p><strong>Category:</strong> {result.task_type}</p>
          <p><strong>Result:</strong> {result.result}</p>
          <p><strong>Status:</strong> {result.status}</p>
        </section>
      )}
    </div>
  )
}

export default AgenticAIPage