segs = """1.0|Adm. direta|ad|2006|2010|
1.0|Instituto Global|outra|2010|2011|
1.0|Instituto Fibra|outra|2011|2013|Fibra
1.0|SPDM|spdm|2013|2019|SPDM
1.0|IDEIAS (IGEDES)|igedes|2019|2022|IDEIAS
1.0|SPDM|spdm|2022|2027|SPDM
2.1|Adm. direta|ad|2006|2009|
2.1|Viva Comunidade|viva|2009|2014|Viva Com.
2.1|Viva Rio|viva|2014|2020|Viva Rio
2.1|RioSaúde|rio|2020|2021|RioSaúde
2.1|Instituto Gnosis|gnosis|2021|2027|Gnosis
2.2|Adm. direta|ad|2006|2009|
2.2|CIAP|outra|2009|2011|CIAP
2.2|Instituto Fibra|outra|2011|2015|Fibra
2.2|Instituto Gnosis|gnosis|2015|2021|Gnosis
2.2|Viva Rio|viva|2021|2027|Viva Rio
3.1|Adm. direta|ad|2006|2009|
3.1|Viva Comunidade e FIOTEC|viva|2009|2014|Viva Com. + FIOTEC
3.1|Viva Rio e FIOTEC|viva|2014|2020|Viva Rio + FIOTEC
3.1|RioSaúde e FIOTEC|rio|2020|2021|RioSaúde + FIOTEC
3.1|Viva Rio (dois contratos)|viva|2021|2027|Viva Rio
3.2|Adm. direta|ad|2006|2010|
3.2|SPDM|spdm|2010|2015|SPDM
3.2|SPDM|spdm|2015|2021|SPDM
3.2|IDEIAS (IGEDES)|igedes|2021|2027|IGEDES
3.3|Adm. direta|ad|2006|2009|
3.3|Viva Comunidade|viva|2009|2014|Viva Com.
3.3|Viva Rio|viva|2014|2021|Viva Rio
3.3|SPDM|spdm|2021|2027|SPDM
4.0|Adm. direta|ad|2006|2010|
4.0|CIAP (rescindido)|outra|2010|2011|
4.0|IABAS|iabas|2011|2019|IABAS
4.0|CEP 28 (emergencial)|outra|2019|2020|
4.0|CEPP e Instituto Gnosis|outra|2020|2022|CEPP/Gn.
4.0|SPDM|spdm|2022|2027|SPDM
5.1|Adm. direta|ad|2006|2011|
5.1|IABAS|iabas|2011|2019|IABAS
5.1|IPCEP|outra|2019|2020|IPCEP
5.1|RioSaúde|rio|2020|2021|RioSaúde
5.1|Instituto Gnosis|gnosis|2021|2027|Gnosis
5.2|Adm. direta|ad|2006|2011|
5.2|IABAS|iabas|2011|2019|IABAS
5.2|IPCEP|outra|2019|2020|IPCEP
5.2|RioSaúde|rio|2020|2021|RioSaúde
5.2|Viva Rio|viva|2021|2027|Viva Rio
5.3|Adm. direta|ad|2006|2009|
5.3|SPDM|spdm|2009|2020|SPDM
5.3|CEPP (rescindido em 2022)|outra|2020|2021|
5.3|SPDM|spdm|2021|2027|SPDM"""
rows=[]
for l in segs.splitlines():
    ap,os_,g,a,b,rot=l.split('|')
    rows.append("{ap:'%s', os:'%s', g:'%s', ini:%s, fim:%s, rot:'%s'}"%(ap,os_,g,a,b,rot))
aps="".join("{ap:'%s'},"%a for a in ['1.0','2.1','2.2','3.1','3.2','3.3','4.0','5.1','5.2','5.3'])[:-1]
leg="{g:'spdm', nome:'SPDM'},{g:'viva', nome:'Viva Rio / Viva Comunidade'},{g:'gnosis', nome:'Instituto Gnosis'},{g:'iabas', nome:'IABAS'},{g:'igedes', nome:'IDEIAS / IGEDES'},{g:'outra', nome:'Outras OS'},{g:'ad', nome:'Administração direta'}"
code = ("export default () => <claude.Visualize data-claude-component='os-por-ap' sources={{segs:{kind:'data', data:[" + ",".join(rows) + "]}, lanes:{kind:'data', data:[" + aps + "]}, leg:{kind:'data', data:[" + leg + "]}}}>{({segs, lanes, leg, datum}) => { "
"const x0 = 64, x1 = 736, a0 = 2006, a1 = 2027, X = a => x0 + (a - a0) / (a1 - a0) * (x1 - x0), y0 = 108, lh = 30, Y = ap => y0 + lh * lanes.findIndex(l => l.ap === ap); "
"const cor = g => g === 'spdm' ? 'var(--cds-chart-categorical-1)' : g === 'viva' ? 'var(--cds-chart-categorical-2)' : g === 'gnosis' ? 'var(--cds-chart-categorical-3)' : g === 'iabas' ? 'var(--cds-chart-categorical-4)' : g === 'igedes' ? 'var(--cds-chart-categorical-5)' : g === 'outra' ? 'var(--cds-chart-muted)' : 'none'; "
"const yb = y0 + lh * lanes.length, anos = [2006, 2008, 2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024, 2026], ink = 'var(--cds-text-primary)', quiet = 'var(--cds-text-secondary)'; "
"return <svg viewBox='0 0 760 500' role='img' aria-label='Toda a rede passou a OS até 2011, e as trocas de gestor se concentram em 2019 a 2021' fontSize='11.5'>"
"<text data-claude-text-id='title' x='24' y='26' fontSize='15' fontWeight='600' fill={ink}>Toda a rede passou a OS até 2011; as trocas se concentram em 2019 a 2021</text>"
"<text data-claude-text-id='subtitle' x='24' y='46' fill={quiet}>Entidade responsável pelo contrato de gestão da APS, por Área de Planejamento, 2006 a 2026</text>"
"<g data-claude-anchor='fases'><rect x={X(2019)} y='66' width={X(2021) - X(2019)} height={yb - 66} fill='var(--cds-chart-reference-tint)'/>"
"<text data-claude-text-id='fase-entrada' x={(X(2009) + X(2012)) / 2} y='84' textAnchor='middle' fontSize='11' fill={quiet}>Entrada</text>"
"<text data-claude-text-id='fase-consolidacao' x={(X(2012) + X(2019)) / 2} y='84' textAnchor='middle' fontSize='11' fill={quiet}>Consolidação</text>"
"<text data-claude-text-id='fase-ruptura' x={(X(2019) + X(2021)) / 2} y='84' textAnchor='middle' fontSize='11' fontWeight='600' fill={ink}>Ruptura</text>"
"<text data-claude-text-id='fase-recomposicao' x={(X(2021) + X(2027)) / 2} y='84' textAnchor='middle' fontSize='11' fill={quiet}>Recomposição</text>"
"<line x1={X(2009)} x2={X(2009)} y1='92' y2={yb} stroke='var(--cds-chart-grid)' strokeDasharray='3 3'/><line x1={X(2012)} x2={X(2012)} y1='92' y2={yb} stroke='var(--cds-chart-grid)' strokeDasharray='3 3'/></g>"
"<g data-claude-anchor='aps'>{lanes.map(l => <text key={l.ap} x='24' y={Y(l.ap) + 18} fontWeight='600' fill={ink} {...datum(l, 'ap')}>{`AP ${l.ap}`}</text>)}</g>"
"<g data-claude-anchor='contratos'>{segs.map(r => { const w = X(r.fim) - X(r.ini) - 2, cabe = r.rot.length * 6.2 + 8 <= w; return <g key={`${r.ap}-${r.ini}`}><rect x={X(r.ini) + 1} y={Y(r.ap) + 4} width={w} height={lh - 8} rx='4' fill={cor(r.g)} fillOpacity={r.g === 'ad' ? 1 : r.g === 'outra' ? 0.35 : 0.75} stroke={r.g === 'ad' ? 'var(--cds-chart-grid)' : 'none'} strokeDasharray={r.g === 'ad' ? '3 3' : 'none'} {...datum(r)}><title>{`AP ${r.ap} · ${r.os} · ${r.ini} a ${r.fim > 2026 ? 2026 : r.fim - 1}`}</title></rect>{cabe ? <text x={X(r.ini) + w / 2 + 1} y={Y(r.ap) + 19} textAnchor='middle' fontSize='10.5' fill={ink} {...datum(r, 'rot')}>{r.rot}</text> : null}</g>; })}</g>"
"<g data-claude-anchor='eixo'>{anos.map(a => <text key={a} x={X(a)} y={yb + 18} textAnchor='middle' fontSize='11' fill={quiet}>{a}</text>)}<line x1={x0} x2={x1} y1={yb + 4} y2={yb + 4} stroke='var(--cds-chart-axis)'/></g>"
"<g data-claude-anchor='legenda'>{leg.map((l, i) => <g key={l.g}><rect x={24 + (i % 4) * 182} y={yb + 36 + Math.floor(i / 4) * 22} width='14' height='12' rx='3' fill={cor(l.g)} fillOpacity={l.g === 'ad' ? 1 : l.g === 'outra' ? 0.35 : 0.75} stroke={l.g === 'ad' ? 'var(--cds-chart-axis)' : 'none'} strokeDasharray={l.g === 'ad' ? '3 3' : 'none'}/><text x={44 + (i % 4) * 182} y={yb + 46 + Math.floor(i / 4) * 22} fontSize='11' fill={ink} {...datum(l, 'nome')}>{l.nome}</text></g>)}</g>"
"</svg>; }}</claude.Visualize>;")
open('fig1.js','w').write(code)
import json; open('fig1.json','w').write(json.dumps(code))
print(len(code)); print(30*10+108+36+44, 'yb+legend')
