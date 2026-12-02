import type { ReactNode } from 'react'
import { Link } from 'react-router'
import styles from './Button.module.css'

type ButtonProps = {
  children: ReactNode
  variant?: 'primary' | 'secondary'
  // Give `to` to make the button navigate to another page...
  to?: string
  // ...or `onClick` to run your own logic when it's clicked.
  onClick?: () => void
  type?: 'button' | 'submit'
  disabled?: boolean
}

function Button({
  children,
  variant = 'primary',
  to,
  onClick,
  type = 'button',
  disabled = false,
}: ButtonProps) {
  const className = `${styles.button} ${styles[variant]}`

  if (to) {
    return (
      <Link to={to} className={className}>
        {children}
      </Link>
    )
  }

  return (
    <button
      type={type}
      className={className}
      onClick={onClick}
      disabled={disabled}
    >
      {children}
    </button>
  )
}

export default Button
