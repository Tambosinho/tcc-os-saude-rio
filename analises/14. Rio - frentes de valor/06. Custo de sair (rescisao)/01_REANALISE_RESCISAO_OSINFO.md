# REANÁLISE DECLARADA (NÃO CONFIRMATÓRIA) DO R1: CRITÉRIO "RESCISÃO COLETIVA MEDIDA NO OSINFO"

Este método foi escrito antes de calcular. **Não é um teste confirmatório.** Os excessos de saída por troca já eram conhecidos (PF_perfil_20_trocas e R1), assim como as contagens de rescisão do OSINFO (pasta 15). O objetivo é verificar se o contraste do R1 se mantém quando a classificação usa a rescisão **observada**, e não o CNPJ do empregador.

## Classificação por troca
- **Medida:** pessoas distintas rescindidas na janela m0±2 do contrato que sai (OSINFO, pasta 15), divididas pelo estoque ESF de todas as CBOs no CNES em s−1, nas unidades da troca.
- **Mensuráveis:** só as OS que identificam o trabalhador no documento de rescisão, isto é, Viva Rio, Gnosis, FAS/CEPP e RioSaúde. Ficam de fora a SPDM, a IDEIAS e o IABAS, que lançam documentos agregados, e o IPCEP, ausente da fonte.
- **COM rescisão coletiva:** razão ≥ 0,5. **SEM rescisão coletiva:** razão < 0,5.
- **5.1/2020:** fica no grupo SEM, com 13 pessoas no contrato da RioSaúde (062/2019), o empregador mantido.

## Desfecho e estimativa
- Mesmo desfecho do R1: excesso por unidade = saída na troca (ausência em s+2 e s+3) − rotatividade de base da própria unidade. Médicos e enfermeiros, unidades com estoque ≥ 3.
- **Estimativa:** diferença entre os grupos (COM − SEM), ponderada pelo estoque, com bootstrap por troca (2.000 réplicas, semente 20261123).
- Também se reportam os pares dentro da mesma AP (mesma AP, trocas diferentes).
