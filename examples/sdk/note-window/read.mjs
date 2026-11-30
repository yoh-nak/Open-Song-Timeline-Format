import { readFileSync } from 'node:fs';
import { readLiteNoteWindow } from 'ostf-sdk-development';
const data = readFileSync('examples/sdk/note-window/phrase.ostfl.json');
const notes = readLiteNoteWindow(data, 3600, 4320, 65536, 128);
console.log(notes.map(n => n.pitch));
