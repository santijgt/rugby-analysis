import Button from '@/components/Button/Button'
import PitchLines from '@/components/PitchLines/PitchLines'
import styles from './Home.module.css'

// The three stages a match goes through. They happen in this order,
// so they're shown as numbered steps.
const STEPS = [
  {
    title: 'Upload',
    text: 'Add a recorded match, filmed from a fixed camera at halfway or one that follows the play.',
  },
  {
    title: 'Analysis',
    text: 'The players are detected and followed frame by frame, on your own computer.',
  },
  {
    title: 'Report',
    text: 'Download a PDF with the key numbers of the match: territory, positions and team shape.',
  },
]

function Home() {
  return (
    <>
      <section className={styles.hero}>
        <PitchLines />
        <div className={styles.heroContent}>
          <h1 className={styles.title}>Match stats from your own footage</h1>
          <p className={styles.lead}>
            Upload a recorded rugby game and get a report on how your team used
            the pitch. No broadcast cameras or tracking hardware needed.
          </p>
          <Button to="/upload">Upload a match</Button>
        </div>
      </section>

      <section className={styles.steps} aria-labelledby="steps-title">
        <h2 id="steps-title" className={styles.stepsTitle}>
          How it works
        </h2>
        <ol className={styles.stepList}>
          {STEPS.map((step, index) => (
            <li key={step.title} className={styles.step}>
              <span className={styles.stepNumber}>{index + 1}</span>
              <h3>{step.title}</h3>
              <p className={styles.stepText}>{step.text}</p>
            </li>
          ))}
        </ol>
      </section>
    </>
  )
}

export default Home
