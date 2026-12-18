import json
rows=json.load(open('rows.json'))
g={'IABAS':'iabas','SPDM':'spdm','Viva Rio':'viva','Gnosis':'gnosis','IGEDES':'igedes'}
nome={'IABAS':'IABAS','SPDM':'SPDM','Viva Rio':'Viva Rio','Gnosis':'Instituto Gnosis','IGEDES':'IDEIAS / IGEDES'}
data=",".join("{ano:%d, os:'%s', g:'%s', v:%s}"%(y,nome[o],g[o],v) for y,o,v in rows if v>0)
code=("export default () => <claude.Visualize data-claude-component='despesa-os' sources={{rows:{kind:'data', data:["+data+"]}}}>{({rows, datum}) => { "
"const ordem = ['iabas', 'spdm', 'viva', 'gnosis', 'igedes'], anos = rows.filter(r => r.g === 'spdm').map(r => r.ano), x0 = 64, y0 = 92, yb = 372, bw = 34; "
"const X = a => x0 + (a - 2012) * 52 + 9, tot = a => rows.filter(r => r.ano === a).reduce((s, r) => s + r.v, 0), Y = v => yb - v / 3000 * (yb - y0); "
"const base = r => rows.filter(q => q.ano === r.ano && ordem.indexOf(q.g) < ordem.indexOf(r.g)).reduce((s, q) => s + q.v, 0); "
"const cor = g => g === 'spdm' ? 'var(--cds-chart-categorical-1)' : g === 'viva' ? 'var(--cds-chart-categorical-2)' : g === 'gnosis' ? 'var(--cds-chart-categorical-3)' : g === 'iabas' ? 'var(--cds-chart-categorical-4)' : 'var(--cds-chart-categorical-5)'; "
"const leg = ordem.map(k => rows.find(r => r.g === k)), ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)'; "
"return <svg viewBox='0 0 760 440' role='img' aria-label='A despesa das cinco OS quase dobrou entre 2012 e 2024, e a IABAS deu lugar ao Instituto Gnosis e ao IGEDES' fontSize='11.5'>"
"<text data-claude-text-id='title' x='24' y='26' fontSize='15' fontWeight='600' fill={ink}>A despesa das cinco OS quase dobrou entre 2012 e 2024, com troca de liderança</text>"
"<text data-claude-text-id='subtitle' x='24' y='46' fill={quiet}>Despesa executada nos contratos de APS, R$ milhões de 2025 (IPCA)</text>"
"<g data-claude-anchor='nota-incompleta'><rect x={X(2019) - 8} y={y0 - 14} width={3 * 52 - 2} height={yb - y0 + 14} fill='var(--cds-chart-reference-tint)'/>"
"<text data-claude-text-id='nota-1' x={X(2019) - 2} y={y0 - 2} fontSize='10.5' fill={quiet}>Série incompleta: faltam</text>"
"<text data-claude-text-id='nota-2' x={X(2019) - 2} y={y0 + 12} fontSize='10.5' fill={quiet}>CEP 28, IPCEP e CEPP</text></g>"
"<g data-claude-anchor='barras'>{rows.map(r => <rect key={`${r.ano}-${r.g}`} x={X(r.ano)} y={Y(base(r) + r.v)} width={bw} height={Y(base(r)) - Y(base(r) + r.v)} fill={cor(r.g)} fillOpacity='0.8' {...datum(r, 'v')}><title>{`${r.ano} · ${r.os}: R$ ${Math.round(r.v).toLocaleString('pt-BR')} mi`}</title></rect>)}</g>"
"<g data-claude-anchor='totais'>{anos.map(a => <text key={a} x={X(a) + bw / 2} y={Y(tot(a)) - 6} textAnchor='middle' fontSize='10.5' fontWeight={a === 2012 || a === 2024 ? 600 : 400} fill={a === 2012 || a === 2024 ? ink : quiet}>{(tot(a) / 1000).toLocaleString('pt-BR', {minimumFractionDigits: 2, maximumFractionDigits: 2})}</text>)}</g>"
"<g data-claude-anchor='eixo-x'><line x1={x0} x2='744' y1={yb} y2={yb} stroke='var(--cds-chart-axis)'/>{anos.map(a => <text key={a} x={X(a) + bw / 2} y={yb + 18} textAnchor='middle' fontSize='11' fill={quiet}>{a}</text>)}</g>"
"<text data-claude-text-id='unidade-totais' x='24' y='68' fontSize='10.5' fill={quiet}>Números sobre as barras: total do ano, em R$ bilhões de 2025</text>"
"<g data-claude-anchor='legenda'>{leg.map((r, i) => <g key={r.g}><rect x={24 + i * 146} y={yb + 36} width='14' height='12' rx='3' fill={cor(r.g)} fillOpacity='0.8'/><text x={44 + i * 146} y={yb + 46} fontSize='11' fill={ink} {...datum(r, 'os')}>{r.os}</text></g>)}</g>"
"</svg>; }}</claude.Visualize>;")
open('fig2.js','w').write(code); print(len(code))
