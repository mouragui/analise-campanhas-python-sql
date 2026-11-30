"""Estudo descritivo reproduzível. Execute a partir da raiz do projeto."""
import csv
import hashlib
import json
import math
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data' / 'bank-full.csv'

def wilson(yes, total):
    if not total:
        return [0, 0]
    p, z = yes / total, 1.96
    center = (p + z*z/(2*total)) / (1+z*z/total)
    delta = z*math.sqrt(p*(1-p)/total + z*z/(4*total*total))/(1+z*z/total)
    return [round(100*(center-delta), 2), round(100*(center+delta), 2)]

def analyze(source=SOURCE):
    with source.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter=';')
        required = {'contact', 'campaign', 'y', 'duration'}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError('Colunas obrigatórias ausentes')
        rows = list(reader)
    if not rows:
        raise ValueError('Base vazia')
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE campaigns (contact TEXT, attempts INTEGER, subscribed INTEGER)')
    cleaned = []
    for row in rows:
        if row['y'] not in {'yes', 'no'}:
            raise ValueError('Rótulo de adesão inválido')
        if row['contact'] not in {'unknown', 'cellular', 'telephone'}:
            raise ValueError('Canal inesperado: revise o dicionário de dados')
        attempts = int(row['campaign'])
        if attempts < 1:
            raise ValueError('Quantidade de contatos inválida')
        cleaned.append((row['contact'], attempts, int(row['y']=='yes')))
    db.executemany('INSERT INTO campaigns VALUES (?, ?, ?)', cleaned)
    def grouped(sql):
        return [dict(group=g, records=n, subscribed=s, rate=round(100*s/n,2), ci95=wilson(s,n)) for g,n,s in db.execute(sql)]
    channels = grouped('SELECT contact, COUNT(*), SUM(subscribed) FROM campaigns GROUP BY contact ORDER BY contact')
    attempts = grouped("SELECT CASE WHEN attempts=1 THEN '1' WHEN attempts=2 THEN '2' WHEN attempts=3 THEN '3' WHEN attempts<=5 THEN '4-5' ELSE '6+' END AS bucket, COUNT(*), SUM(subscribed) FROM campaigns GROUP BY bucket ORDER BY CASE bucket WHEN '1' THEN 1 WHEN '2' THEN 2 WHEN '3' THEN 3 WHEN '4-5' THEN 4 ELSE 5 END")
    yes = sum(r[2] for r in cleaned)
    exact = Counter(tuple(r.items()) for r in rows)
    duplicates = sum(v-1 for v in exact.values())
    unknown = {key:sum(r[key]=='unknown' for r in rows) for key in rows[0]}
    missing = {key:sum(r[key]=='' for r in rows) for key in rows[0]}
    result = dict(source='UCI Bank Marketing, bank-full.csv', source_url='https://archive.ics.uci.edu/dataset/222/bank+marketing', doi='10.24432/C5K306', license='CC BY 4.0', sha256=hashlib.sha256(source.read_bytes()).hexdigest(), records=len(rows), subscribed=yes, rate=round(100*yes/len(rows),2), channels=channels, attempts=attempts, quality=dict(exact_duplicate_rows=duplicates, empty_fields=missing, unknown_fields={k:v for k,v in unknown.items() if v}), limitations=['Estudo descritivo observacional; não estima efeito causal.', 'Dados históricos de um banco português; não representam campanhas atuais no Brasil.', 'Canal unknown foi mantido como categoria explícita.', 'As contagens representam registros da base, não clientes únicos verificados.', 'A duração da ligação é conhecida após o contato e não deve ser usada como preditor pré-contato.', 'Sem custos, receita ou teste controlado: não é possível calcular ROI ou recomendar um canal como vencedor.', 'Intervalos de Wilson são referências descritivas sob suposição binomial; não corrigem dependência entre registros, seleção ou comparações múltiplas.'])
    db.close()
    return result

def main():
    result=analyze()
    reports=ROOT/'reports'; reports.mkdir(exist_ok=True)
    (reports/'metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    for name in ['channels','attempts']:
        with (reports/f'{name}.csv').open('w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=['group','records','subscribed','rate','ci95']);writer.writeheader();writer.writerows(result[name])
    lines=['# Análise de campanhas bancárias', '', 'Estudo de portfólio iniciado com apoio de IA. Objetivo: praticar e explicar uma análise reproduzível, sem atribuir resultados a clientes reais.', '', '## Pergunta', '', 'Como a adesão a depósito a prazo varia por canal de contato e quantidade de contatos registrados?', '', '## Resultado geral', '', f"Foram analisados {result['records']:,} registros e {result['subscribed']:,} adesões: taxa observada de {result['rate']}%.", '', '## Por canal', '', '| Canal | Registros | Adesões | Taxa (%) |', '|---|---:|---:|---:|']
    lines += [f"| {r['group']} | {r['records']} | {r['subscribed']} | {r['rate']} |" for r in result['channels']]
    lines += ['', '## Por quantidade de contatos', '', '| Contatos na campanha | Registros | Adesões | Taxa (%) |', '|---|---:|---:|---:|']
    lines += [f"| {r['group']} | {r['records']} | {r['subscribed']} | {r['rate']} |" for r in result['attempts']]
    lines += ['', '## Interpretação', '', 'As taxas diferem entre grupos, mas a escolha do canal e o número de contatos podem refletir seleção, dificuldade de conversão e outras características da campanha. Não concluir que aumentar ou reduzir contatos causará a mesma diferença. Antes de recomendar mudanças, seriam necessários dados operacionais atuais e um teste controlado.', '', '## Qualidade e limites', ''] + ['- '+x for x in result['limitations']]
    lines += ['', f"Linhas exatamente duplicadas: {result['quality']['exact_duplicate_rows']}. Não foram removidas automaticamente: não há identificador para decidir se são duplicatas indevidas.", '', 'Valores unknown foram contabilizados por coluna em metrics.json, separados de campos vazios.', '', '## Fonte e atribuição', '', 'Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306. Licença CC BY 4.0. Análise e agregações produzidas neste projeto.', '']
    (reports/'analise.md').write_text('\n'.join(lines),encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['records','subscribed','rate','channels','attempts']},ensure_ascii=False))

if __name__=='__main__': main()
