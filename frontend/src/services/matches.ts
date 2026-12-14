export type UploadResult = {
  id: string
  camera_type: string
}

export async function uploadMatch(
  video: File,
  cameraType: string,
): Promise<UploadResult> {
  const formData = new FormData()
  formData.append('video', video)
  formData.append('camera_type', cameraType)

  const response = await fetch('/api/matches', {
    method: 'POST',
    body: formData,
  })

  if (!response.ok) {
    const error = await response.json()
    if (typeof error.detail === 'string') {
      throw new Error(error.detail)
    }

    throw new Error('Upload failed. Please try again')
  }

  return response.json()
}
