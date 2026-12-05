import styles from './BackendStatus.module.css'

// The three possible results of the connection check.
export type ServerStatus = 'checking' | 'online' | 'offline'

// What the indicator says for each status.
const LABELS: Record<ServerStatus, string> = {
  checking: 'Connecting…',
  online: 'Server ready',
  offline: 'Server offline',
}

type BackendStatusProps = {
  status: ServerStatus
}

// Small indicator showing whether the analysis server (the backend) answers.
// It only displays the status it receives; the check itself lives elsewhere.
function BackendStatus({ status }: BackendStatusProps) {
  return (
    // role="status": screen readers announce the text when it changes
    <p className={`${styles.status} ${styles[status]}`} role="status">
      <span className={styles.light} aria-hidden="true" />
      {LABELS[status]}
    </p>
  )
}

export default BackendStatus
