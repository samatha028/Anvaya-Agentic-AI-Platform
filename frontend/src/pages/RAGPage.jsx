
import { useState } from 'react'
import API from '../services/api'

function RAGPage() {
  const [file, setFile] = useState(null)
  const [question, setQuestion] = useState('')
  const [answer, setAnswer] = useState('')
  const [context, setContext] = useState('')
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')

  const handleUpload = async (e) => {
    e.preventDefault()

    if (!file) {
      setMessage('Please select a document first.')
      return
    }

    const formData = new FormData()
    formData.append('file', file)

    try {
      setLoading(true)
      setMessage('')
      const response = await API.post('/rag/upload', formData)
      setMessage(response.data.message || 'Document uploaded successfully!')
      setFile(null)
    } catch (error) {
      setMessage(error.response?.data?.detail || 'Document upload failed.')
    } finally {
      setLoading(false)
    }
  }

  const handleAsk = async (e) => {
    e.preventDefault()

    if (!question.trim()) {
      setMessage('Please enter a question.')
      return
    }

    try {
      setLoading(true)
      setMessage('')
      setAnswer('')
      setContext('')

      const response = await API.post('/rag/ask', {
        question: question
      })

      setAnswer(response.data.answer || '')
      setContext(response.data.context || '')
    } catch (error) {
      setMessage(error.response?.data?.detail || 'Unable to get an answer.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-container">
      <h1>Knowledge Base (RAG)</h1>
      <p>Upload documents and ask questions using AI.</p>

      <section className="card">
        <h2>Upload Document</h2>
        <form onSubmit={handleUpload}>
          <input
            type="file"
            accept=".txt,.pdf,.docx"
            onChange={(e) => setFile(e.target.files[0])}
          />
          <button type="submit" disabled={loading || !file}>
           {loading ? 'Uploading...' : 'Upload Document'}
        </button>
          </form>
      </section>

      <section className="card">
        <h2>Ask a Question</h2>
        <form onSubmit={handleAsk}>
          <input
            type="text"
            placeholder="Enter your question..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />
          <button type="submit" disabled={loading}>
            {loading ? 'Processing...' : 'Ask AI'}
          </button>
        </form>

        {answer && (
          <div>
            <h3>AI Answer</h3>
            <p>{answer}</p>
          </div>
        )}

        {context && (
          <div>
            <h3>Retrieved Context</h3>
            <p>{context}</p>
          </div>
        )}
      </section>

      {message && <p>{message}</p>}
    </div>
  )
}

export default RAGPage
