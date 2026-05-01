function PipelineProgress({ progress, currentStage }) {
  const stages = [
    'Frame Extraction',
    'Scene Detection', 
    'Caption Generation',
    'Text Aggregation',
    'Translation',
    'TTS',
    'Audio Merging'
  ]

  const progressPercent = (progress / stages.length) * 100

  return (
    <div className="pipeline-progress">
      <h2>Processing Pipeline</h2>
      <div className="progress-bar">
        <div className="progress" style={{ width: `${progressPercent}%` }}></div>
      </div>
      <div className="stages">
        {stages.map((stage, index) => (
          <div 
            key={stage} 
            className={`stage ${index < progress ? 'completed' : index === progress ? 'current' : 'pending'}`}
          >
            <span className="stage-name">{stage}</span>
            <span className="status">
              {index < progress ? '✓' : index === progress ? '⟳' : '○'}
            </span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default PipelineProgress