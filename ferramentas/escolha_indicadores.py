#!/usr/bin/env python3
"""As cinco escolhas com os números da época e teste dos indicadores no Setor Básico.

    python3 ferramentas/escolha_indicadores.py      (rodar na raiz; precisa de pandas e openpyxl)

Gera relatorios/carteira/2026/Indicadores_na_escolha_1T26.xlsx com: os quatro indicadores pedidos em duas datas,
todos os indicadores da base no 1T26 e o teste (correlação de postos entre o indicador na data em que o balanço
já era público e o retorno total dos 12 meses seguintes).
Suzano, 31/03/2026: a CVM traz 280.207.650 ações em tesouraria (28,2 mi em dez/25 e 31,0 mi em jun/26); lido como
28.020.765, provável dígito a mais.
"""
import csv
import itertools
import os

import numpy as np
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
F=["PRIO3","CSMG3","SBSP3","RECV3","KLBN11"]
C=[r for r in csv.DictReader(open('carteira/basico.csv'))]; T=[r['ticker'] for r in C]
Px={}
def px(t,d,adj=False):
    if t not in Px: Px[t]=pd.read_csv(f'dados/mercado/precos/{t}.csv',sep=';',index_col='data')
    s=Px[t].loc[:d].iloc[-1]; return s.fechamento_ajustado if adj else s.fechamento
CL={"PETR4":("PETR3","PETR4"),"PETR3":("PETR3","PETR4"),"BRAP4":("BRAP3","BRAP4"),"GGBR4":("GGBR3","GGBR4"),"GOAU4":("GOAU3","GOAU4"),"USIM5":("USIM3","USIM5"),"BRKM5":("BRKM3","BRKM5"),"KLBN11":("KLBN3","KLBN4")}
def fator(t,a):  # desdobramentos depois da data a
    e=pd.read_csv(f'dados/mercado/eventos/{t}.csv',sep=';'); f=1
    for x in e[(e.data>a)&e.tipo.str.startswith('desd')].valor: n,m=str(x).split(':'); f*=float(n)/float(m)
    return f
def ind(b,per,tipo):
    d=pd.read_csv(f'dados/base/{b}/indicadores.csv',sep=';'); d=d[(d.tipo_periodo==tipo)&(d.periodo==per)].drop_duplicates('indicador').set_index('indicador'); return d
def tab(saldo,per,tipo,dia):
    R={}
    for t in T:
        if t=='PETR3': continue
        a=pd.read_csv(f'dados/base/{t}/acoes.csv',sep=';').set_index('data_referencia').loc[saldo]
        on,pn=float(a.on),float(a.pn)
        if t=='SUZB3' and saldo=='2026-03-31': on=1264117615-28020765
        i=ind(t,per,tipo); v=pd.to_numeric(i.valor,errors='coerce')
        k=CL.get(t,(t,)); f=fator(k[0],saldo)
        cap=(on*f*px(k[0],dia)+(pn*f*px(k[1],dia) if len(k)>1 else 0))/1e3
        if t=='SBSP3': cap=(on+pn)*f*px(t,dia)/1e3
        ins=i.loc['p_l'].insumos; luc=float(ins.split('Lucro dos Controladores')[1].split('= ')[1].split(';')[0].replace('.','').replace(',','.'))
        ins=i.loc['p_vp'].insumos; pl=float(ins.split('PL dos Controladores')[1].split('= ')[1].split(';')[0].replace('.','').replace(',','.'))
        R[t]=dict(preco=px(t,dia),cap=cap/1e3,luc=luc/1e3,f=f,p_l=cap/luc,p_vp=cap/pl,base_pl=v.p_l,roic=v.roic,roe=v.roe,roa=v.roa,dl=v.dl_ebitda,eg=v.endiv_geral)
    return pd.DataFrame(R).T
def rank(d,cols):
    pts=0
    for c in cols:
        s=d[c].copy()
        if c in('p_l','p_vp'): s[s<=0]=float('inf')
        if c=='roe': s[d.p_vp<=0]=-9
        asc=c in('p_l','p_vp','dl','eg')
        pts=pts+(len(d)-s.rank(ascending=asc,method='min'))+1
    return pts.sort_values(ascending=False)
A=tab('2026-03-31','LTM 1T26','ltm','2026-05-15'); B=tab('2025-12-31','2025','anual','2026-04-01')
U=[t for t in T if t not in('PETR3','GOAU4','BRAP4')]
DT={'4T23':('2023-12-29','2024-04-01'),'1T24':('2024-03-28','2024-05-16'),'2T24':('2024-06-28','2024-08-15'),'3T24':('2024-09-30','2024-11-18'),'4T24':('2024-12-30','2025-04-01'),'1T25':('2025-03-31','2025-05-16'),'2T25':('2025-06-30','2025-08-15'),'3T25':('2025-09-30','2025-11-17'),'4T25':('2025-12-30','2026-04-01'),'1T26':('2026-03-31','2026-05-15'),'2T26':('2026-06-30','2026-08-17')}
def load(per):
    D=pd.DataFrame({t:pd.to_numeric(ind(t,'LTM '+per,'ltm').valor,errors='coerce') for t in T if t!='PETR3'}).T
    q,d=DT[per]
    if per=='1T26':
        k=(1264117615-28020765)/983909965; m=D.loc['SUZB3','valor_mercado']; 
        for c in('p_l','p_vp','p_sr','valor_mercado'): D.loc['SUZB3',c]*=k
        D.loc['SUZB3','ev']+=m*(k-1)
        for c in('ev_ebitda','ev_ebit'): D.loc['SUZB3',c]=D.loc['SUZB3','ev']/((D.loc['SUZB3','ev']-m*(k-1))/D.loc['SUZB3',c])
        for c in('dy','dy_declarado'): D.loc['SUZB3',c]/=k
    r=pd.Series({t:px(t,d)/px(t,q) for t in D.index})
    N=pd.DataFrame(index=D.index)
    N['Lucro/preço (1/P/L)']=1/D.p_l/r; N['Patrimônio/preço (1/P/VP)']=1/D.p_vp/r; N['Receita/preço (1/PSR)']=1/D.p_sr/r
    ev2=D.ev+D.valor_mercado*(r-1); N['EBITDA/EV']=D.ev/D.ev_ebitda/ev2; N['EBIT/EV']=D.ev/D.ev_ebit/ev2
    N['DY caixa']=D.dy/r; N['DY competência']=D.dy_declarado/r; N['Payout']=D.payout
    i=D.p_vp<=0
    for c in D.columns:
        if c not in('p_l','p_vp','p_sr','ev','ev_ebitda','ev_ebit','dy','dy_declarado','payout','preco','lpa','vpa','divida_bruta','divida_liquida'): N[c]=D[c]
    N.loc[i,'roe']=np.nan; 
    for c in('part_terceiros','imob_pl','cresc_pl'): N.loc[i,c]=np.nan
    # DL/EBITDA com EBITDA<=0: pior valor
    e=(D.dl_ebitda<0)&(D.divida_liquida>0); N.loc[e,'dl_ebitda']=99
    N['retorno_12m']=[px(t,d,1)/px(t,str(int(d[:4])-1)+d[4:],1)-1 for t in D.index]
    return N,d
MENOS={'endiv_geral','part_terceiros','comp_endiv','dl_ebitda','perfil_divida','imob_pl','imob_rnc','pme','pmr','ciclo_operacional','ciclo_financeiro','cresc_dl','beta','cresc_ativo'}
def sp(a,b):
    m=a.notna()&b.notna(); return a[m].rank().corr(b[m].rank())
def run(H,V,pers=DT):
    O={}
    for p in pers:
        N,d=load(p); f=(pd.Timestamp(d)+pd.DateOffset(months=H)).strftime('%Y-%m-%d')
        if f>'2026-12-26': continue
        f=min(f,'2026-12-23'); y=pd.Series({t:px(t,f,1)/px(t,d,1)-1 for t in V})
        O[p]={c:(sp(N.loc[V,c],y) if N.loc[V,c].notna().sum()>=min(8,len(V)) else np.nan)*(-1 if c in MENOS else 1) for c in N}
    return pd.DataFrame(O)

NOME={r['ticker']:(r['empresa'],r['subsetor']) for r in C}
def folha(wb,titulo,nota,cab,linhas,fmt):
    w=wb.create_sheet(titulo); w.append([nota]); w.append([]); w.append(cab); w['A1'].alignment=Alignment(wrap_text=True,vertical='top')
    w.merge_cells(start_row=1,start_column=1,end_row=1,end_column=min(len(cab),9)); w.row_dimensions[1].height=78
    for x in w[3]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='4B0F2C'); x.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
    for l in linhas: w.append([None if isinstance(v,float) and v!=v else v for v in l])
    for r in w.iter_rows(min_row=4):
        for x in r:
            f=fmt(r,x); 
            if f and isinstance(x.value,(int,float)): x.number_format=f
        if r[0].value in F: 
            for x in r: x.fill=PatternFill('solid',fgColor='F5DCD6')
    for i in range(1,len(cab)+1): w.column_dimensions[w.cell(3,i).column_letter].width=(30 if i==1 else 24 if i==2 and titulo.startswith('Todos') else 13) if titulo!='Quatro indicadores' else (24 if i==2 else 13)
    w.freeze_panes='B4'; return w
if __name__=='__main__':
    A=tab('2026-03-31','LTM 1T26','ltm','2026-05-15'); B=tab('2025-12-31','2025','anual','2026-04-01')
    pos={}
    for n,d in(('1T26',A),('4T25',B)):
        v=[rank(d,['p_l','p_vp',r,e]) for r in('roic','roe','roa') for e in('dl','eg')]
        pos[n]=pd.DataFrame([(x.rank(ascending=False,method='min')) for x in v])
    wb=Workbook(); wb.remove(wb.active)
    L=[]
    for n,d,dia in(('1T26',A,'15/05/2026'),('4T25',B,'01/04/2026')):
        for t in d.index:
            r=d.loc[t]; L.append([t,NOME[t][1],n,dia,r.preco,r.p_l if r.p_l>0 else 'prejuízo',r.p_vp if r.p_vp>0 else 'PL negativo',r.roa,r.roic,r.dl,r.eg,int(pos[n][t].min()),int(pos[n][t].max())])
    folha(wb,'Quatro indicadores','Balanço e preço da época. Preço ajustado a desdobramentos (Sabesp 5 por 1 em 29/04/2026). Lucro de 12 meses. ROI = lucro ÷ ativo médio (DuPont); ROIC ao lado. Posição: melhor e pior colocação entre 19 empresas em 6 versões de pontuação com pesos iguais (reconstrução própria, não é o ranking original). PETR3 e PETR4 são a mesma empresa. Fontes: CVM (DFP/ITR) e Yahoo Finance. Exercício acadêmico, sem recomendação de investimento.',
        ['Ação','Subsetor','Balanço','Preço de','Preço (R$)','P/L','P/VP','ROI (ROA)','ROIC','Dív. líq./EBITDA','Endiv. geral','Melhor posição','Pior posição'],L,lambda r,x:{5:'0.00',6:'0.0',7:'0.00',8:'0.0%',9:'0.0%',10:'0.0',11:'0.0%'}.get(x.column))
    M=ind('PRIO3','LTM 1T26','ltm'); V={t:pd.to_numeric(ind(t,'LTM 1T26','ltm').valor,errors='coerce') for t in A.index}
    k=(1264117615-28020765)/983909965
    s=V['SUZB3'].copy(); vm=s.valor_mercado; s[['p_l','p_vp','p_sr','valor_mercado']]*=k; novo=s.ev+vm*(k-1); s[['ev_ebitda','ev_ebit']]*=novo/s.ev; s['ev']=novo; s[['dy','dy_declarado','lpa','vpa']]/=k; V['SUZB3']=s
    ordem=F+[t for t in A.index if t not in F]
    L=[[M.nome[i],M.grupo[i],M.unidade[i]]+[float(V[t].get(i,np.nan)) for t in ordem] for i in M.index]
    folha(wb,'Todos os indicadores 1T26','Os 49 indicadores da base fundamentalista em 31/03/2026 (12 meses até o 1T26; múltiplos com o preço de 31/03/2026). As cinco escolhas vêm primeiro. Célula vazia = não calculável. P/L ou P/VP negativo não tem leitura tradicional. Suzano com a tesouraria corrigida (ver docstring do script). Fonte: CVM e Yahoo Finance.',
        ['Indicador','Grupo','Unidade']+ordem,L,lambda r,x:{'%':'0.0%','x':'0.00','dias':'0','R$':'0.00'}.get(r[2].value,'#,##0') if x.column>3 else None)
    dis=['CSNA3','BRKM5','CSAN3','USIM5']; a=run(12,U); b=run(12,[t for t in U if t not in dis])
    nm=lambda c:M.nome.get(c,c); R=pd.DataFrame({'t':a.mean(axis=1),'mn':a.min(axis=1),'p':(a>0).sum(axis=1),'n':a.notna().sum(axis=1),'s':b.mean(axis=1)}).sort_values('t',ascending=False)
    folha(wb,'Teste dos indicadores','Correlação de postos (−1 a +1) entre o indicador e o retorno total dos 12 meses seguintes, 17 empresas, 8 datas (balanços do 4T23 ao 3T25; preço depois do prazo legal de entrega). Sinal ajustado: positivo = o lado considerado melhor rendeu mais. As janelas se sobrepõem (na prática, pouco mais de dois anos e meio), então isto é indício, não prova. "Sem quatro" exclui CSN, Braskem, Cosan e Usiminas. A última janela vai até 23/12/2026, mais de 12 meses quando couber.' .replace(', mais de 12 meses quando couber',''),
        ['Indicador','Média','Pior data','Datas positivas','Datas','Média sem quatro']+list(a.columns),[[nm(i),r.t,r.mn,int(r.p),int(r.n),r.s]+[float(z) for z in a.loc[i]] for i,r in R.iterrows()],lambda r,x:'0.00' if x.column in(2,3) or x.column>5 else None)
    wb.save('relatorios/carteira/2026/Indicadores_na_escolha_1T26.xlsx')
    print(R.round(2).head(16)); print(A.loc[F,['p_l','p_vp','roa','roic','dl','eg']].round(3)); print({n:{t:(int(p[t].min()),int(p[t].max())) for t in p} for n,p in pos.items()})
