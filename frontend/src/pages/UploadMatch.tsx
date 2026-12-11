import { useState, type SubmitEvent } from 'react'
import Button from '@/components/Button/Button'
import UploadFeedback, {
  type UploadStatus,
} from '@/components/UploadFeedback/UploadFeedback'
import styles from './UploadMatch.module.css'
import { uploadMatch } from '@/services/matches'

// The two kinds of footage the analysis supports.
const CAMERA_TYPES = [
  {
    value: 'fixed',
    title: 'Fixed camera',
    text: 'Filmed from one spot at halfway, without moving. Gives the most accurate positions.',
  },
  {
    value: 'following',
    title: 'Following camera',
    text: 'The camera turns to follow the play. Positions are estimated from the pitch lines.',
  },
]

function UploadMatch() {
  const [camType, setCamType] = useState('')
  const [videoFile, setVideoFile] = useState<File | null>(null)
  const [fileDrag, setFileDrag] = useState(false)
  const somethingMissing = videoFile == null || !camType
  const [uploadStatus, setUploadStatus] = useState<UploadStatus>('idle')
  const [uploadError, setUploadError] = useState('')

  async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault()
    if (!videoFile) return
    setUploadStatus('uploading')
    setUploadError('')
    try {
      await uploadMatch(videoFile, camType)
      setUploadStatus('done')
    } catch (error) {
      setUploadStatus('error')
      setUploadError(error instanceof Error ? error.message : 'Upload failed')
    }
  }

  return (
    <div className={styles.page}>
      <header className={styles.intro}>
        <h1 className={styles.title}>Upload a match</h1>
        <p className={styles.lead}>
          Choose a recorded game and tell us how it was filmed. The analysis
          runs on this computer, so the video never leaves it.
        </p>
      </header>

      <form className={styles.form} onSubmit={handleSubmit}>
        <section className={styles.step} aria-labelledby="file-title">
          <h2 id="file-title" className={styles.stepTitle}>
            Match video
          </h2>

          <label
            className={
              fileDrag
                ? `${styles.dropZone} ${styles.dragging}`
                : styles.dropZone
            }
            onDragOver={(event) => {
              setFileDrag(true)
              event.preventDefault()
            }}
            onDrop={(event) => {
              setFileDrag(false)
              event.preventDefault()
              setVideoFile(event.dataTransfer.files?.[0] ?? null)
            }}
            onDragLeave={() => setFileDrag(false)}
          >
            <input
              className={styles.fileInput}
              type="file"
              name="video"
              accept="video/mp4,video/quicktime"

              onChange={(event) =>
                setVideoFile(event.target.files?.[0] ?? null)
              }
            />
            <span className={styles.dropTitle}>
              Drop the video here, or click to choose a file
            </span>
            <span className={styles.dropHint}>MP4 or MOV, from one camera</span>
            {videoFile && (
              <span className={styles.fileName}>{videoFile.name}</span>
            )}
          </label>
        </section>

        <fieldset className={styles.step}>
          <legend className={styles.stepTitle}>How was it filmed?</legend>
          <div className={styles.options}>
            {CAMERA_TYPES.map((camera) => (
              <label key={camera.value} className={styles.option}>
                <input
                  className={styles.radio}
                  type="radio"
                  name="cameraType"
                  value={camera.value}
                  checked={camera.value === camType}
                  onChange={() => setCamType(camera.value)}
                />
                <span className={styles.optionTitle}>{camera.title}</span>
                <span className={styles.optionText}>{camera.text}</span>
              </label>
            ))}
          </div>
        </fieldset>

        <div className={styles.actions}>
          <Button
            type="submit"
            disabled={somethingMissing || uploadStatus === 'uploading'}
          >
            {uploadStatus === 'uploading' ? 'Uploading…' : 'Start analysis'}
          </Button>
          <p className={styles.note}>
            A full match takes about as long to analyse as it lasts. You can
            leave the page open while it runs.
          </p>
          <UploadFeedback status={uploadStatus} errorMessage={uploadError} />
        </div>
      </form>
    </div>
  )
}

export default UploadMatch
