import styles from './PitchLines.module.css'

// A rugby pitch seen from above, drawn as thin chalk lines.
// Units are decimetres: the field of play is 100 m long (1000) and 70 m wide (700).
// Purely decorative, so it's hidden from screen readers.
function PitchLines() {
  return (
    <svg
      className={styles.pitch}
      viewBox="-60 -10 1120 720"
      preserveAspectRatio="xMidYMid slice"
      aria-hidden="true"
    >
      {/* Touchlines and dead-ball lines (outline including the in-goal areas) */}
      <rect x="-50" y="0" width="1100" height="700" />

      {/* Try lines */}
      <line x1="0" y1="0" x2="0" y2="700" />
      <line x1="1000" y1="0" x2="1000" y2="700" />

      {/* 22-metre lines */}
      <line x1="220" y1="0" x2="220" y2="700" />
      <line x1="780" y1="0" x2="780" y2="700" />

      {/* Halfway line */}
      <line x1="500" y1="0" x2="500" y2="700" />

      {/* 10-metre lines, dashed */}
      <line className={styles.dashed} x1="400" y1="0" x2="400" y2="700" />
      <line className={styles.dashed} x1="600" y1="0" x2="600" y2="700" />

      {/* 5-metre lines from the try lines, dashed */}
      <line className={styles.dashed} x1="50" y1="0" x2="50" y2="700" />
      <line className={styles.dashed} x1="950" y1="0" x2="950" y2="700" />

      {/* 5 m and 15 m lines parallel to the touchlines, dashed */}
      <line className={styles.dashed} x1="0" y1="50" x2="1000" y2="50" />
      <line className={styles.dashed} x1="0" y1="150" x2="1000" y2="150" />
      <line className={styles.dashed} x1="0" y1="550" x2="1000" y2="550" />
      <line className={styles.dashed} x1="0" y1="650" x2="1000" y2="650" />
    </svg>
  )
}

export default PitchLines
