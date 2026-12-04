// Style tokens per variant. Engine-agnostic values; scene.js and hud.js map them.
// Variants (see notes.md): magi = faithful to the reference, aras = grown from the
// Aras dashboard's own palette, holo = bold hologram (Lemo hologram-hud grammar).

export const STYLES = {
  magi: {
    name: 'A · Faithful (Eva reference)',
    bg: '#000000',
    line: '#ff6a1a',        // hazard orange: structure, rules, headings
    lineDim: '#6e2a07',
    fill: '#050302',        // scene fills (near black)
    yes: '#79ffad',         // phosphor green: ONLY a yes vote
    no: '#ff2b2b',          // reject / danger
    onYes: '#050505',       // text on green
    text: '#ff6a1a',
    threat: '#ff2b2b',
    hw: '#ffd2b0',          // Aras hardware highlight
    sceneMode: 'schematic', // dark fills + orange edges
    bloom: 0.35,
    scanlines: 0.10,
    panel: { shape: 'chamfer', stroke: 4, fillIdle: 'transparent' },
    font: {
      heading: "'SerifC', serif",  // heavy condensed serif (stands in for Mincho kanji)
      label: "'ArchivoV', sans-serif",
      mono: "'Mono', monospace",
    },
  },
  aras: {
    name: 'B · Aras-native (dashboard palette)',
    bg: '#080816',
    line: '#2196f3',
    lineDim: '#1a2a55',
    fill: '#12122a',
    yes: '#4caf50',
    no: '#f44336',
    onYes: '#04140a',
    text: '#e8ecff',
    threat: '#f44336',
    hw: '#ffffff',
    sceneMode: 'solid',
    bloom: 0,
    scanlines: 0,
    panel: { shape: 'rounded', stroke: 3, fillIdle: '#1a1a30' },
    font: {
      heading: "'ArchivoV', sans-serif",
      label: "'ArchivoV', sans-serif",
      mono: "'Mono', monospace",
    },
  },
  holo: {
    name: 'C · Bold (hologram)',
    bg: '#02070b',
    line: '#62d9ff',        // one cold hue for everything at rest
    lineDim: '#0f3a4a',
    fill: '#02070b',
    yes: '#7cff9e',         // spent only on locked values / yes votes
    no: '#ff3b3b',
    onYes: '#02140a',
    text: '#bff1ff',
    threat: '#ff3b3b',
    hw: '#ffffff',
    sceneMode: 'wire',
    bloom: 0.6,
    scanlines: 0.06,
    panel: { shape: 'plate', stroke: 2, fillIdle: 'rgba(2,10,16,0.78)' },
    font: {
      heading: "'ArchivoV', sans-serif",
      label: "'ArchivoV', sans-serif",
      mono: "'Mono', monospace",
    },
  },
};
