import { NavLink } from 'react-router'
import styles from './Header.module.css'

// The pages shown in the navigation, in order.
// `path` must match the routes defined in App.tsx.
const NAV_ITEMS = [
  { path: '/', label: 'Home' },
  { path: '/upload', label: 'Upload a match' },
  { path: '/about', label: 'About' },
]

function Header() {
  return (
    <header className={styles.header}>
      <div className={styles.inner}>
        <NavLink to="/" className={styles.brand}>
          Rugby Analysis
        </NavLink>

        <nav aria-label="Main">
          <ul className={styles.links}>
            {NAV_ITEMS.map((item) => (
              <li key={item.path}>
                <NavLink
                  to={item.path}
                  // `end` stops "/" from counting as active on every page
                  end={item.path === '/'}
                  className={({ isActive }) =>
                    isActive ? `${styles.link} ${styles.active}` : styles.link
                  }
                >
                  {item.label}
                </NavLink>
              </li>
            ))}
          </ul>
        </nav>
      </div>
    </header>
  )
}

export default Header
