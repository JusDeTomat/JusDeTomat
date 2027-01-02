// Generates the profile's images (assets/cards/*.svg).
//
// Edit PROJECTS below, then run:  npm install && npm run cards
//
// Text is drawn as outlines, because an SVG in a README can't load a web font.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { blobatar } from 'blobatar';
import { happy, idle, love, scared, sleepy, surprised, thinking, unsure, wink } from 'blobatar/expression';
import opentype from 'opentype.js';
import { ICONS } from './icons.mjs';

const ROOT = new URL('..', import.meta.url);
const OUT = new URL('assets/cards/', ROOT);

const INK = '#1b1813', INK2 = '#2b2721', CREAM = '#f5f0e7', WHITE = '#fffdf9', MUTED = '#b5aca0';
const PINK = '#d40068', LIME = '#cbe849', RED = '#f5515a', YELLOW = '#fad643', BLUE = '#5dbce9',
    GREEN = '#45b36b', VIOLET = '#7e5bff', ORANGE = '#ff943f', MINT = '#57d3a5';

// ---------------------------------------------------------------- text
const font = (name, weight) => {
    const file = readFileSync(new URL(`node_modules/@fontsource/${name}/files/${name}-latin-${weight}-normal.woff`, ROOT));
    return opentype.parse(file.buffer.slice(file.byteOffset, file.byteOffset + file.byteLength));
};
const DISPLAY = font('bowlby-one-sc', 400), BODY = font('sofia-sans', 600), BOLD = font('sofia-sans', 700);

const width = (f, s, size) => f.getAdvanceWidth(s, size);
function text(f, s, x, y, size, fill, anchor = 'start') {
    const w = width(f, s, size);
    const left = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
    return `<path fill="${fill}" d="${f.getPath(s, left, y, size).toPathData(1)}"/>`;
}

// ---------------------------------------------------------------- pieces
const STYLE = `<style>
.bob{animation:bob 2.8s ease-in-out infinite}
.hop{animation:hop 7s ease-in-out infinite}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 4.6s infinite}
.float{animation:float 3s ease-in-out infinite}
.pulse{animation:pulse 3.2s ease-in-out infinite}
.caret{animation:caret 1.1s steps(1) infinite}
.draw{stroke-dasharray:1;animation:draw 5s ease-in-out infinite}
.chomp{animation:chomp .5s steps(1) infinite}
.chomp2{animation:chomp .5s -.25s steps(1) infinite}
.fly{offset-rotate:0deg;animation:fly 4s ease-in-out infinite alternate}
.slide{animation:slide 2s ease-in-out infinite alternate}
.grow{transform-box:fill-box;transform-origin:bottom;animation:grow 5s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-3px)}}
@keyframes hop{0%,10%,100%{transform:none}4%{transform:translateY(-9px) rotate(-3deg)}}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
@keyframes float{50%{transform:translate(-4px,-4px)}}
@keyframes pulse{50%{opacity:.35}}
@keyframes caret{50%{opacity:0}}
@keyframes draw{0%{stroke-dashoffset:1}60%,100%{stroke-dashoffset:0}}
@keyframes chomp{50%{opacity:0}}
@keyframes fly{to{offset-distance:100%}}
@keyframes slide{to{transform:translateX(44px)}}
@keyframes grow{0%,10%{transform:scaleY(var(--from))}45%,85%{transform:none}100%{transform:scaleY(var(--from))}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>`.replace(/\n/g, '');

/** One of Pessos's creatures, in a circle or free, with a leaf when it is the tomato. */
function creature(seed, hue, expression, x, y, size, { delay = 0, leaf = false, ring = false } = {}) {
    const raw = blobatar(seed, { hue, tone: 0.5, expression });
    const tomato = (markup) => (leaf ? markup.replace(/fill="#\w+"/, 'fill="#ff4b3e"') : markup);
    const inner = tomato(raw.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, ''));
    // The last coloured group holds the eyes.
    const at = inner.lastIndexOf('<g fill=');
    const eyes = `${inner.slice(0, at)}<g class="blink" style="animation-delay:${-delay * 1.7}s"${inner.slice(at + 2)}`;
    const stalk = leaf
        ? `<g transform="translate(0 -13)"><path d="M50 27C44 15 31 13 24 18c6 1 9 4 10 8-6 0-10 3-12 8 7-3 13-3 18-1 1 5 4 9 10 12 3-5 5-9 5-13 6-1 12 1 18 6 0-7-4-11-10-13 3-3 6-5 11-5-7-6-18-5-24 7z" fill="#3f9b4b"/><path d="M50 30c-1-9 0-15 5-21" fill="none" stroke="#2f7a3b" stroke-width="5" stroke-linecap="round"/></g>`
        : '';
    const disc = ring ? `<circle cx="50" cy="50" r="58" fill="${ring}" stroke="${WHITE}" stroke-width="5"/>` : '';
    return `<g transform="translate(${x} ${y}) scale(${size / 100})">${disc}<g class="bob" style="animation-delay:${-delay}s">${eyes}${stalk}</g></g>`;
}

/** A Pessos card: a flat colour, a white edge, a hard shadow, a little askew. */
const card = (x, y, w, h, fill, tilt, inner, { r = 22, edge = 6, cls = '', delay = 0 } = {}) =>
    `<g transform="rotate(${tilt} ${x + w / 2} ${y + h / 2})"><g${cls ? ` class="${cls}" style="animation-delay:${delay}s"` : ''}>` +
    `<rect x="${x + 6}" y="${y + 8}" width="${w}" height="${h}" rx="${r}" fill="#000"/>` +
    `<rect x="${x + edge / 2}" y="${y + edge / 2}" width="${w - edge}" height="${h - edge}" rx="${r - edge / 2}" fill="${fill}" stroke="${WHITE}" stroke-width="${edge}"/>` +
    `${inner}</g></g>`;

function pills(names, x, y, fill, color, size = 17) {
    let out = '';
    for (const name of names) {
        const w = width(BOLD, name, size) + 26;
        out += `<rect x="${x}" y="${y}" width="${w.toFixed(1)}" height="32" rx="16" fill="${fill}"/>` + text(BOLD, name, x + w / 2, y + 22, size, color, 'middle');
        x += w + 8;
    }
    return out;
}

const svg = (w, h, title, body) =>
    `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${STYLE}<title>${title}</title>${body}</svg>\n`;

// ---------------------------------------------------------------- what each card shows, in a 130x100 box
const line = (d, c, w = 6, more = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${more}/>`;

const SCENES = {
    rag: (c) =>
        `<rect x="6" y="6" width="62" height="82" rx="9" fill="${WHITE}"/>` + line('M20 26h34M20 42h34M20 58h18', INK, 5) +
        `<g class="float"><circle cx="76" cy="58" r="20" fill="${YELLOW}" stroke="${c}" stroke-width="7"/>${line('M91 73l15 15', c, 9)}</g>`,
    call: (c) => text(DISPLAY, '{', 8, 76, 84, c) + text(DISPLAY, '}', 78, 76, 84, c) + `<rect class="caret" x="57" y="22" width="11" height="52" rx="3" fill="${PINK}"/>`,
    maze: (c) =>
        `<rect x="6" y="4" width="92" height="92" rx="10" fill="${INK}"/>` + line('M28 4v46M28 72v24M50 26v70M50 26h26M76 48v48', '#57503f', 6) +
        line('M17 14v47h22V15h48v68', c === INK ? LIME : c, 7, 'class="draw" pathLength="1"'),
    fly: (c) => {
        const d = 'M12 82L42 34L72 62L112 14';
        return line(d, c, 6) + [[12, 82], [42, 34], [72, 62], [112, 14]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="${WHITE}" stroke="${c}" stroke-width="5"/>`).join('') +
            `<circle class="fly" style="offset-path:path('${d}')" r="9" fill="${PINK}"/>`;
    },
    threads: (c) => [12, 38, 64, 90].map((y, i) => line(`M6 ${y}h98`, c, 6, 'opacity=".35"') +
        `<rect class="slide" style="animation-duration:${1.6 + i * 0.5}s" x="${6 + (i % 2) * 8}" y="${y - 9}" width="44" height="18" rx="9" fill="${[YELLOW, WHITE, PINK, LIME][i]}"/>`).join(''),
    sort: (c) => {
        const from = [64, 26, 82, 42, 92, 14], to = [...from].sort((a, b) => a - b);
        const colors = [RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET];
        return `<rect x="0" y="0" width="122" height="104" rx="12" fill="${c}"/>` + to.map((h, i) =>
            `<rect class="grow" style="--from:${(from[i] / h).toFixed(2)}" x="${9 + i * 18}" y="${97 - h * 0.95}" width="14" height="${(h * 0.95).toFixed(1)}" rx="3" fill="${colors[i]}"/>`).join('');
    },
    pac: () => {
        const mouth = (a) => `M44 50L${44 + 38 * Math.cos(a)} ${50 - 38 * Math.sin(a)}A38 38 0 1 0 ${44 + 38 * Math.cos(a)} ${50 + 38 * Math.sin(a)}Z`;
        return `<path class="chomp" d="${mouth(0.62)}" fill="${YELLOW}"/><path class="chomp2" d="${mouth(0.12)}" fill="${YELLOW}"/>` +
            [94, 118, 142].map((x) => `<circle cx="${x}" cy="50" r="6" fill="${WHITE}"/>`).join('');
    },
    net: (c) => {
        const n = [[60, 12], [16, 46], [104, 46], [34, 88], [86, 88]];
        return [[0, 1], [0, 2], [1, 3], [2, 4], [3, 4], [1, 2]].map(([a, b]) => line(`M${n[a]}L${n[b]}`, c, 6)).join('') +
            n.map(([x, y], i) => `<circle${i ? '' : ' class="pulse"'} cx="${x}" cy="${y}" r="11" fill="${i ? WHITE : PINK}" stroke="${c}" stroke-width="5"/>`).join('');
    },
};

// ---------------------------------------------------------------- data
// slug, title, line, chips, colour, type colour, scene, its creature
const PROJECTS = [
    ['rag', 'RAG against the machine', 'Ask questions about a codebase', ['Python', 'BM25', 'LLM'], RED, INK, 'rag', ['rag-2', 230, thinking]],
    ['call-me-maybe', 'Call Me Maybe', 'LLM function calling, always valid JSON', ['Python', 'PyTorch'], YELLOW, INK, 'call', ['call-1', 2, wink]],
    ['a-maze-ing', 'A-Maze-ing', 'Maze generator and solver', ['Python', 'Graphs'], BLUE, INK, 'maze', ['maze-3', 55, unsure]],
    ['fly-in', 'Fly-in', 'Drone fleet pathfinding in 3D', ['Python', 'Dijkstra'], LIME, INK, 'fly', ['fly-1', 300, surprised]],
    ['codexion', 'Codexion', 'Threads fighting for resources', ['C', 'pthreads'], VIOLET, WHITE, 'threads', ['codex-2', 119, scared]],
    ['push-swap', 'push_swap', 'Sorting with two stacks', ['C', 'Algorithms'], ORANGE, INK, 'sort', ['push-1', 165, happy]],
    ['pac-man', 'Pac-Man', 'Playable arcade game', ['Python', 'Pygame'], INK2, WHITE, 'pac', ['ghost-4', 2, scared]],
    ['netpractice', 'NetPractice', 'Network configuration puzzles', ['TCP/IP'], GREEN, INK, 'net', ['net-2', 55, love]],
];

// ---------------------------------------------------------------- images
function header() {
    const hand = [
        [486, 100, ORANGE, -18, 'pessos-site-3', 230, idle],
        [566, 68, MINT, -7, 'pessos-site-5', 300, love],
        [650, 62, YELLOW, 4, 'pessos-site-2', 119, happy],
    ].map(([x, y, fill, tilt, seed, hue, mood], i) =>
        card(x, y, 138, 190, fill, tilt, creature(seed, hue, mood, x + 9, y + 18, 78, { delay: i })));
    const [x, y] = [730, 92];
    const front = card(x, y, 148, 200, PINK, 15,
        creature('tomat-24', 27, idle, x + 12, y + 44, 124, { delay: 0.6, leaf: true }), { cls: 'hop' });
    const tag = 'Student developer at 42 Lyon';
    const w = width(BOLD, tag, 21) + 36;
    return svg(900, 350, 'JusDeTomat, student developer at 42 Lyon',
        `<rect x="0" y="0" width="900" height="350" rx="28" fill="${INK}"/>` +
        `<g transform="rotate(-2 180 84)"><rect x="52" y="66" width="${w}" height="42" rx="21" fill="#000"/><rect x="48" y="61" width="${w}" height="42" rx="21" fill="${LIME}"/>${text(BOLD, tag, 48 + w / 2, 89, 21, INK, 'middle')}</g>` +
        text(DISPLAY, 'JusDe', 44, 190, 92, CREAM) + text(DISPLAY, 'Tomat', 44, 272, 92, RED) +
        text(BODY, 'C, Python and LLMs', 48, 312, 24, MUTED) + hand.join('') + front);
}

function stack() {
    const names = Object.keys(ICONS), gap = 820 / names.length;
    return svg(900, 200, names.join(', '),
        `<rect x="0" y="0" width="900" height="200" rx="28" fill="${CREAM}"/>` +
        text(DISPLAY, 'In my hand', 44, 46, 26, INK) +
        names.map((name, i) => {
            const cx = 40 + gap * (i + 0.5);
            return `<g class="hop" style="animation-delay:${i * 0.35}s;transform-origin:${cx}px 110px"><rect x="${cx - 42}" y="66" width="84" height="84" rx="18" fill="#d9d0c1"/>` +
                `<rect x="${cx - 42}" y="62" width="84" height="84" rx="18" fill="${WHITE}"/>` +
                `<path transform="translate(${cx - 23} 81) scale(1.917)" d="${ICONS[name]}" fill="${PINK}"/></g>` +
                text(BOLD, name, cx, 178, 18, INK, 'middle');
        }).join(''));
}

function featured() {
    const bar = (d, c = '#cfc6b8') => line(d, c, 6);
    const art =
        card(500, 52, 168, 214, WHITE, -3,
            `<rect x="552" y="72" width="98" height="28" rx="14" fill="${LIME}"/>${line('M566 86h70', INK, 5)}` +
            bar('M522 126h122M522 146h104M522 166h72') +
            `<rect x="606" y="154" width="34" height="24" rx="12" fill="${PINK}"/>${text(BOLD, '1', 623, 172, 17, WHITE, 'middle')}` +
            bar('M522 194h116M522 214h88'), { edge: 0, r: 16 }) +
        card(688, 40, 166, 214, WHITE, 4,
            line('M710 68h62', INK, 8) + bar('M710 96h120M710 114h108') +
            `<rect class="pulse" x="700" y="130" width="142" height="46" rx="8" fill="${YELLOW}"/>${line('M710 144h120M710 162h84', INK, 6)}` +
            bar('M710 194h118M710 212h96'), { edge: 0, r: 16 }) +
        creature('sourcia-1', 230, happy, 640, 190, 92, { delay: 1 });
    return svg(900, 320, 'Sourcia',
        card(10, 12, 872, 290, PINK, -0.6,
            text(BOLD, 'Featured project', 46, 70, 22, '#ffd3e6') + text(DISPLAY, 'Sourcia', 43, 138, 72, WHITE) +
            text(BODY, 'Ask your company’s documents.', 46, 180, 23, WHITE) +
            text(BODY, 'Answers always cite their sources. 100% local.', 46, 209, 20.5, WHITE) +
            pills(['Python', 'JavaScript', 'RAG', 'Ollama'], 46, 236, INK, WHITE), { r: 28 }) + art);
}

function project([, title, about, chips, fill, ink, scene, [seed, hue, mood]], i) {
    const [x, y, w, h] = [12, 10, 412, 268];
    const size = Math.min(40, (40 * (w - 52)) / width(DISPLAY, title, 40));
    return svg(440, 296, title, card(x, y, w, h, fill, i % 4 === 0 || i % 4 === 3 ? -1.1 : 1.1,
        `<g transform="translate(${x + 28} ${y + 26})">${SCENES[scene](ink)}</g>` +
        creature(seed, hue, mood, x + w - 116, y + 28, 84, { delay: i * 0.7, ring: 'rgb(255 255 255/.35)' }) +
        text(DISPLAY, title, x + 26, y + 174, size, ink) + text(BODY, about, x + 27, y + 203, 20, ink) +
        pills(chips, x + 26, y + 217, ink === INK ? INK : WHITE, ink === INK ? WHITE : INK)));
}

const title = (label) => {
    const w = width(DISPLAY, label, 30) + 52;
    return svg(Math.ceil(w + 24), 74, label, card(8, 8, w, 54, LIME, -1.5, text(DISPLAY, label, 8 + w / 2, 46, 30, INK, 'middle'), { r: 18, edge: 5 }));
};

function button(label) {
    const w = width(BOLD, label, 26) + 76;
    return svg(Math.ceil(w + 12), 72, label,
        `<rect x="6" y="9" width="${w}" height="58" rx="29" fill="#000"/><rect x="2" y="3" width="${w}" height="58" rx="29" fill="${PINK}" stroke="${WHITE}" stroke-width="4"/>` +
        text(BOLD, label, 2 + w / 2, 41, 26, WHITE, 'middle'));
}

mkdirSync(OUT, { recursive: true });
const save = (name, content) => writeFileSync(new URL(`${name}.svg`, OUT), content);
save('header', header());
save('stack', stack());
save('menu', title('On the menu'));
save('sourcia', featured());
save('portfolio', button('See my portfolio'));
PROJECTS.forEach((p, i) => save(p[0], project(p, i)));
