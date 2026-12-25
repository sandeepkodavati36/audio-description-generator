import { useState, useEffect } from 'react'
import axios from 'axios'
import UploadSection from './components/UploadSection'
import PipelineProgress from './components/PipelineProgress'
import ResultSection from './components/ResultSection'

const apiOrigin = import.meta.env.VITE_API_URL || 'http://localhost:5000'
const API = `${apiOrigin.startsWith('http') ? apiOrigin : `https://${apiOrigin}`}/api`

function App() {
  const [jobId, setJobId] = useState(null)
  const [phase, setPhase] = useState(null)
  const [status, setStatus] = useState(null)
  const [jobData, setJobData] = useState(null)

  const handleUpload = async (file, language) => {
    const formData = new FormData()
    formData.append('video', file)
    formData.append('language', language)

    try {
      const response = await axios.post(`${API}/upload`, formData)
      setJobId(response.data.job_id)
      setPhase(null)
      setStatus(null)
      setJobData(null)
    } catch (error) {
      console.error('Upload failed', error)
    }
  }

  const handleReset = () => {
    setJobId(null)
    setPhase(null)
    setStatus(null)
    setJobData(null)
  }

  useEffect(() => {
    if (jobId) {
      const pollStatus = async () => {
        try {
          const res = await axios.get(`${API}/status/${jobId}`)
          console.log('Job data received:', res.data)
          setStatus(res.data)
          setPhase(res.data.status)

          if (res.data.status === 'done' || res.data.status === 'completed') {
            setJobData(res.data.result || res.data)
            clearInterval(interval)
          } else if (res.data.status === 'error') {
            setJobData(res.data)
            clearInterval(interval)
          }
        } catch (error) {
          console.error('Status check failed', error)
        }
      }

      const interval = setInterval(pollStatus, 2000)
      pollStatus()

      return () => clearInterval(interval)
    }
  }, [jobId])

  return (
    <div className="app">
      <h1>Audio Description Generator</h1>
      
      {!jobId && <UploadSection onUpload={handleUpload} />}
      
      {phase === 'processing' && status && (
        <PipelineProgress progress={status.progress} currentStage={status.progress} />
      )}
      
      {jobData && (
        <ResultSection
          jobData={jobData}
          phase={phase}
          jobId={jobId}
          onReset={handleReset}
          apiBase={API}
        />
      )}
    </div>
  )
}

export default App