export async function isBackendOnline(): Promise<boolean> {
  try {
    const response = await fetch('/api/health')
    if (!response.ok) {
      return false
    }
    const data = await response.json()
    return data.status === 'ok'
  } catch {
    return false
  }
}
