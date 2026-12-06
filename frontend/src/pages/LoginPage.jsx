
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import API from '../services/api'

function LoginPage() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const navigate = useNavigate()

  const handleLogin = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)

    const formData = new URLSearchParams()
    formData.append('username', email)
    formData.append('password', password)

    try {
      const response = await API.post('/users/login', formData)
      localStorage.setItem('access_token', response.data.access_token)
      navigate('/', { replace: true })
    } catch (error) {
      setError(error.response?.data?.detail || 'Login failed. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const styles = {
    page: {
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #07152e, #102b55, #164e80)',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      padding: '30px 20px',
      fontFamily: 'Arial, sans-serif',
      boxSizing: 'border-box'
    },
    container: {
      width: '100%',
      maxWidth: '1050px',
      display: 'flex',
      flexWrap: 'wrap',
      alignItems: 'center',
      justifyContent: 'center',
      gap: '45px'
    },
    hero: {
      flex: '1 1 350px',
      color: 'white',
      padding: '20px'
    },
    logo: {
      fontSize: '34px',
      fontWeight: 'bold',
      letterSpacing: '1px',
      marginBottom: '12px'
    },
    tagline: {
      color: '#a9c9ed',
      fontSize: '17px',
      lineHeight: '1.7'
    },
    features: {
      marginTop: '35px',
      lineHeight: '2.5',
      color: '#d8e8fa',
      fontSize: '15px'
    },
    card: {
      flex: '1 1 340px',
      maxWidth: '420px',
      background: '#ffffff',
      borderRadius: '20px',
      padding: '42px 35px',
      boxShadow: '0 20px 60px rgba(0,0,0,0.3)',
      boxSizing: 'border-box'
    },
    heading: {
      fontSize: '28px',
      color: '#102b55',
      margin: '0 0 10px'
    },
    subtitle: {
      color: '#718096',
      marginBottom: '30px',
      fontSize: '14px'
    },
    label: {
      display: 'block',
      color: '#263b59',
      fontSize: '14px',
      fontWeight: '600',
      marginBottom: '8px'
    },
    input: {
      width: '100%',
      padding: '14px',
      border: '1px solid #d7e0ec',
      borderRadius: '9px',
      fontSize: '15px',
      outline: 'none',
      boxSizing: 'border-box',
      marginBottom: '22px'
    },
    passwordWrapper: {
      position: 'relative'
    },
    toggle: {
      position: 'absolute',
      right: '12px',
      top: '13px',
      border: 'none',
      background: 'transparent',
      color: '#245a91',
      cursor: 'pointer',
      fontWeight: '600'
    },
    button: {
      width: '100%',
      padding: '15px',
      background: 'linear-gradient(90deg, #1765c1, #2489df)',
      color: 'white',
      border: 'none',
      borderRadius: '9px',
      fontSize: '16px',
      fontWeight: 'bold',
      cursor: 'pointer',
      marginTop: '5px'
    },
    error: {
      color: '#c62828',
      background: '#fff0f0',
      padding: '12px',
      borderRadius: '8px',
      fontSize: '13px',
      marginBottom: '18px'
    },
    footer: {
      textAlign: 'center',
      color: '#9aa8b8',
      fontSize: '12px',
      marginTop: '28px'
    }
  }

  return (
    <div style={styles.page}>
      <div style={styles.container}>

        <div style={styles.hero}>
          <div style={styles.logo}>✦ ANVAYA</div>

          <h1 style={{
  fontSize: '30px',
  lineHeight: '1.3',
  color: '#ffffff',
  fontWeight: 'bold'
}}>
  Agentic AI Platform
</h1>

          <p style={styles.tagline}>
            Intelligent Automation.
            <br />
            Connected Knowledge.
            <br />
            Smarter Business Operations.
          </p>

          <div style={styles.features}>
            <div>✓ Agentic AI Automation</div>
            <div>✓ Retrieval Augmented Generation (RAG)</div>
            <div>✓ Intelligent Workflow Management</div>
            <div>✓ AI-powered Task Processing</div>
          </div>
        </div>

        <div style={styles.card}>
          <h2 style={styles.heading}>Welcome Back!</h2>

          <p style={styles.subtitle}>
            Sign in to your Anvaya workspace
          </p>

          <form onSubmit={handleLogin}>
            <label style={styles.label}>Email Address</label>

            <input
              style={styles.input}
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoComplete="username"
              required
            />

            <label style={styles.label}>Password</label>

            <div style={styles.passwordWrapper}>
              <input
                style={{ ...styles.input, paddingRight: '65px' }}
                type={showPassword ? 'text' : 'password'}
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                autoComplete="current-password"
                required
              />

              <button
                type="button"
                style={styles.toggle}
                onClick={() => setShowPassword(!showPassword)}
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>

            {error && <div style={styles.error}>{error}</div>}

            <button
              type="submit"
              style={{
                ...styles.button,
                opacity: loading ? 0.7 : 1
              }}
              disabled={loading}
            >
              {loading ? 'Signing in...' : 'Sign In →'}
            </button>
          </form>

          <div style={styles.footer}>
            © 2026 Anvaya Agentic AI Platform
            <br />
            Intelligent Automation Platform
          </div>
        </div>

      </div>
    </div>
  )
}

export default LoginPage
