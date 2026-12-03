import Button from '@/components/Button/Button'
import styles from './UploadMatch.module.css'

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
  // TODO (Santiago): state for the chosen file and the chosen camera type.

  return (
    <div className={styles.page}>
      <header className={styles.intro}>
        <h1 className={styles.title}>Upload a match</h1>
        <p className={styles.lead}>
          Choose a recorded game and tell us how it was filmed. The analysis
          runs on this computer, so the video never leaves it.
        </p>
      </header>

      {/* TODO (Santiago): onSubmit handler that sends the video to the backend */}
      <form className={styles.form}>
        <section className={styles.step} aria-labelledby="file-title">
          <h2 id="file-title" className={styles.stepTitle}>
            Match video
          </h2>

          {/* The whole box is a <label>, so clicking anywhere opens the file picker.
              TODO (Santiago): onDragOver / onDrop handlers for drag and drop,
              and onChange on the input to store the chosen file. */}
          <label className={styles.dropZone}>
            <input
              className={styles.fileInput}
              type="file"
              name="video"
              accept="video/mp4,video/quicktime"
            />
            <span className={styles.dropTitle}>
              Drop the video here, or click to choose a file
            </span>
            <span className={styles.dropHint}>MP4 or MOV, from one camera</span>
            {/* TODO (Santiago): show the chosen file's name here once there is one */}
          </label>
        </section>

        <fieldset className={styles.step}>
          <legend className={styles.stepTitle}>How was it filmed?</legend>
          <div className={styles.options}>
            {CAMERA_TYPES.map((camera) => (
              <label key={camera.value} className={styles.option}>
                {/* TODO (Santiago): make this controlled with your state
                    (checked + onChange) */}
                <input
                  className={styles.radio}
                  type="radio"
                  name="cameraType"
                  value={camera.value}
                />
                <span className={styles.optionTitle}>{camera.title}</span>
                <span className={styles.optionText}>{camera.text}</span>
              </label>
            ))}
          </div>
        </fieldset>

        <div className={styles.actions}>
          {/* TODO (Santiago): disable until a file and a camera type are chosen */}
          <Button type="submit">Start analysis</Button>
          <p className={styles.note}>
            A full match takes about as long to analyse as it lasts. You can
            leave the page open while it runs.
          </p>
        </div>
      </form>
    </div>
  )
}

export default UploadMatch
