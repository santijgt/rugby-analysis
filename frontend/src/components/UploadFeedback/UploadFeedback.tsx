import styles from './UploadFeedback.module.css'

// The stages of an upload, as the page shows them.
export type UploadStatus = 'idle' | 'uploading' | 'done' | 'error'

type UploadFeedbackProps = {
  status: UploadStatus
  // Only used when status is 'error'
  errorMessage?: string
}

// Message under the upload form saying how the upload is going.
// It only displays what it receives; the upload itself happens in the page.
function UploadFeedback({ status, errorMessage }: UploadFeedbackProps) {
  if (status === 'idle') {
    return null
  }

  if (status === 'uploading') {
    return (
      <div className={`${styles.feedback} ${styles.uploading}`} role="status">
        <p className={styles.heading}>Uploading the video</p>
        <p>Keep this page open until it finishes.</p>
        <span className={styles.track} aria-hidden="true">
          <span className={styles.bar} />
        </span>
      </div>
    )
  }

  if (status === 'done') {
    return (
      <div className={`${styles.feedback} ${styles.done}`} role="status">
        <p className={styles.heading}>Video uploaded</p>
        <p>
          The match is saved on this computer. Automatic analysis arrives in a
          later version.
        </p>
      </div>
    )
  }

  return (
    <div className={`${styles.feedback} ${styles.error}`} role="alert">
      <p className={styles.heading}>The upload didn't work</p>
      <p>{errorMessage || 'Something went wrong. Please try again.'}</p>
    </div>
  )
}

export default UploadFeedback
