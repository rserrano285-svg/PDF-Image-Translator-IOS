import { translateImageToCanvas, canvasToBlob } from './image-translate';

export async function translateImageIOS(blob: Blob, to: string, name: string) {
  const result = await translateImageToCanvas(blob, to);
  const out = await canvasToBlob(result.canvas, 'image/png');
  const preview = result.canvas.toDataURL('image/png');
  return { blob: out, text: result.text, ocrText: result.ocrText, name, preview };
}
