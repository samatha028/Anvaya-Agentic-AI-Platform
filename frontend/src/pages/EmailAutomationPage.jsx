
import { useState } from 'react'
import API from '../services/api'

function EmailAutomationPage() {
  const [to, setTo] = useState('')
  const [subject, setSubject] = useState('')
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setResult(null)

    try {
      const response = await API.post('/email/send', {
        to,
        subject,
        message,
      })

      setResult({
        success: true,
        message: response.data.message || 'Email sent successfully!',
      })

      setTo('')
      setSubject('')
      setMessage('')
    } catch (error) {
      setResult({
        success: false,
        message:
          error.response?.data?.detail ||
          'Failed to send email. Please check backend and n8n.',
      })
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page-container">
      <h1>Email Automation</h1>
      <p>Send emails automatically using Anvaya AI and n8n.</p>

      <form onSubmit={handleSubmit} className="email-form">
        <label>Recipient Email</label>
        <input
          type="email"
          value={to}
          onChange={(e) => setTo(e.target.value)}
          placeholder="Enter recipient email"
          required
        />

        <label>Subject</label>
        <input
          type="text"
          value={subject}
          onChange={(e) => setSubject(e.target.value)}
          placeholder="Enter email subject"
          required
        />

        <label>Message</label>
        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Write your email message"
          rows={6}
          required
        />

        <button type="submit" disabled={loading}>
          {loading ? 'Sending...' : 'Send Email'}
        </button>
      </form>

      {result && (
        <p style={{ color: result.success ? 'green' : 'red' }}>
          {result.message}
        </p>
      )}
    </div>
  )
}

export default EmailAutomationPage
