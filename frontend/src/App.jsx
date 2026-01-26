import { useState, useRef, useEffect } from 'react'
import { Upload, Send, FileText, Loader2, BookOpen } from 'lucide-react'
import './index.css'

function App() {
  const [messages, setMessages] = useState([
    { role: 'ai', content: "Hi! Upload a textbook PDF, and I'll help you study it." }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [isUploading, setIsUploading] = useState(false)
  const [fileName, setFileName] = useState('')
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleFileUpload = async (e) => {
    const file = e.target.files[0]
    if (!file) return

    if (file.type !== 'application/pdf') {
      alert('Please upload a PDF file.')
      return
    }

    setIsUploading(true)
    setFileName(file.name)

    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await fetch('http://localhost:8000/upload', {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) throw new Error('Upload failed')

      const data = await response.json()
      setMessages(prev => [...prev, {
        role: 'ai',
        content: `I've processed "${file.name}" (${data.chunks_processed} chunks). Ask me anything about it!`
      }])
    } catch (error) {
      console.error(error)
      setFileName('')
      alert('Error uploading file. Make sure backend is running.')
    } finally {
      setIsUploading(false)
    }
  }

  const handleSend = async () => {
    if (!input.trim() || isLoading) return

    const userMessage = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', content: userMessage }])
    setIsLoading(true)

    try {
      const response = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: userMessage }),
      })

      if (!response.ok) throw new Error('Chat failed')

      const data = await response.json()
      setMessages(prev => [...prev, { role: 'ai', content: data.answer }])
    } catch (error) {
      console.error(error)
      setMessages(prev => [...prev, { role: 'ai', content: "Sorry, I couldn't connect to the Study Buddy brain. is the backend running?" }])
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="auth-container">
      {/* Sidebar / Upload Area */}
      <div className="sidebar">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '1rem' }}>
          <BookOpen color="var(--accent-color)" size={28} />
          <h1>Study Buddy</h1>
        </div>

        <p className="text-sm">
          A local-first AI tutor. Upload your textbook to get started.
        </p>

        <label className={`upload-area ${isUploading ? 'dragging' : ''}`}>
          <input
            type="file"
            accept=".pdf"
            onChange={handleFileUpload}
            style={{ display: 'none' }}
            disabled={isUploading}
          />
          {isUploading ? (
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '0.5rem' }}>
              <Loader2 className="animate-spin" size={32} color="var(--accent-color)" />
              <span>Processing...</span>
            </div>
          ) : fileName ? (
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '0.5rem' }}>
              <FileText size={32} color="var(--text-primary)" />
              <span style={{ wordBreak: 'break-all' }}>{fileName}</span>
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '0.5rem' }}>
              <Upload size={32} color="var(--text-secondary)" />
              <span>Click to Upload PDF</span>
            </div>
          )}
        </label>

        <div style={{ marginTop: 'auto' }}>
          <p className="text-sm" style={{ opacity: 0.5 }}>Powered by Local LLMs</p>
        </div>
      </div>

      {/* Main Chat Area */}
      <div className="main-chat">
        <div className="messages-container">
          {messages.map((msg, idx) => (
            <div key={idx} className={`message ${msg.role}`}>
              {msg.content}
            </div>
          ))}
          {isLoading && (
            <div className="message ai">
              <div className="typing-indicator">
                <span></span><span></span><span></span>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        <div className="input-area">
          <input
            type="text"
            className="chat-input"
            placeholder="Ask a question about your book..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            disabled={isLoading}
          />
          <button
            className="send-btn"
            onClick={handleSend}
            disabled={isLoading || !input.trim()}
          >
            <Send size={20} />
          </button>
        </div>
      </div>
    </div>
  )
}

export default App
