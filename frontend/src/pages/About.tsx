import styles from './About.module.css'

// The tools the app is built with, and what each one does in it.
const STACK = [
  { name: 'React + TypeScript', role: 'The interface you are using now' },
  {
    name: 'FastAPI (Python)',
    role: 'Receives the videos and serves the results',
  },
  {
    name: 'OpenCV + RF-DETR',
    role: 'Finds and follows the players in each frame',
  },
  { name: 'Docker', role: 'Runs everything on your computer with one click' },
]

function About() {
  return (
    <div className={styles.page}>
      <h1 className={styles.title}>About</h1>

      <section className={styles.section}>
        <h2 className={styles.sectionTitle}>What it is</h2>
        <p>
          Rugby Analysis turns a recorded rugby match into statistics. It is
          made for amateur clubs and coaches who film their own games and want
          to see how their team used the pitch, without paying for professional
          analysis tools.
        </p>
        <p>
          The video is analysed on your own computer. Nothing is uploaded to an
          outside server.
        </p>
      </section>

      <section className={styles.section}>
        <h2 className={styles.sectionTitle}>How it is built</h2>
        <dl className={styles.stack}>
          {STACK.map((item) => (
            <div key={item.name} className={styles.stackItem}>
              <dt className={styles.stackName}>{item.name}</dt>
              <dd className={styles.stackRole}>{item.role}</dd>
            </div>
          ))}
        </dl>
      </section>

      <section className={styles.section}>
        <h2 className={styles.sectionTitle}>Who made it</h2>
        <p>
          Santiago Grodsinsky, as the final project of the Higher Technician in
          Multiplatform Application Development (DAM), 2026–2027.
        </p>
      </section>
    </div>
  )
}

export default About
