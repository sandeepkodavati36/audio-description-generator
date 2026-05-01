import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'

const LANGUAGES = [
  { code: 'en', name: 'English' },
  { code: 'hi', name: 'Hindi' },
  { code: 'te', name: 'Telugu' },
  { code: 'ta', name: 'Tamil' },
  { code: 'kn', name: 'Kannada' },
  { code: 'ml', name: 'Malayalam' },
  { code: 'bn', name: 'Bengali' },
  { code: 'mr', name: 'Marathi' },
  { code: 'es', name: 'Spanish' },
  { code: 'fr', name: 'French' }
]

function UploadSection({ onUpload }) {
  const [selectedFile, setSelectedFile] = useState(null)
  const [language, setLanguage] = useState('en')

  const onDrop = useCallback((acceptedFiles) => {
    setSelectedFile(acceptedFiles[0])
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: 'video/*',
    multiple: false
  })

  const handleSubmit = () => {
    if (selectedFile) {
      onUpload(selectedFile, language)
    }
  }

  return (
    <div className="upload-section">
      <div {...getRootProps()} className={`drop-zone ${isDragActive ? 'active' : ''}`}>
        <input {...getInputProps()} />
        {selectedFile ? (
          <p>Selected: {selectedFile.name}</p>
        ) : (
          <p>{isDragActive ? 'Drop the video here...' : 'Drag & drop a video file here, or click to select'}</p>
        )}
      </div>
      
      <select value={language} onChange={(e) => setLanguage(e.target.value)}>
        {LANGUAGES.map((lang) => (
          <option key={lang.code} value={lang.code}>{lang.name}</option>
        ))}
      </select>
      
      <button onClick={handleSubmit} disabled={!selectedFile}>Process Video</button>
    </div>
  )
}

export default UploadSection