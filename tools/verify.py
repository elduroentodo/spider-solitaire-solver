from collections import Counter
from pathlib import Path
from copy import deepcopy
import argparse

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description="Independently replay a winning Spider Solitaire route.")
parser.add_argument("--deal", type=Path, default=ROOT / "data/fixed-deal.txt")
parser.add_argument("--route", type=Path, default=ROOT / "solutions/fixed-deal-win.txt")
args = parser.parse_args()
ranks='A23456789TJQK'; suits='cdhs'
def rank(c):return ranks.index(c[0])+1
def same_run(cards):return all(a[1]==b[1] and rank(a)==rank(b)+1 for a,b in zip(cards,cards[1:]))
def fmt(c):return c[0].replace('T','10')+dict(zip(suits,'♣♦♥♠'))[c[1]]
def fmtseq(cards):return ' '.join(map(fmt,cards))
lines=args.deal.read_text().splitlines()
hidden=[];vis=[]
for l in lines[:10]:
 h,v=l.split('/');hidden.append(h.split());vis.append(v.split())
stock=[l.split() for l in lines[10:]]
initial=deepcopy((hidden,vis));inventory=Counter(c for col in hidden+vis+stock for c in col)
assert inventory==Counter({r+s:2 for r in ranks for s in suits})
removed=[];rows=[];checks=[];stage=0

def clear(i):
 rev=[]; completed=[]
 while True:
  if not vis[i] and hidden[i]:
   c=hidden[i].pop();vis[i].append(c);rev.append(c)
  if len(vis[i])>=13 and rank(vis[i][-1])==1 and same_run(vis[i][-13:]):
   cards=vis[i][-13:];del vis[i][-13:];removed.extend(cards);completed.append(cards[0][1]);continue
  break
 return rev,completed

def balance():
 assert Counter(c for col in hidden+vis+stock[stage:] for c in col)+Counter(removed)==inventory
for l in args.route.read_text().splitlines():
 x=l.split()
 if not x or not x[0].isdigit():break
 step=int(x[0]);assert step==len(rows)+1
 if x[1]=='L':
  assert stage<5 and all(vis)
  for j,c in enumerate(stock[stage]):vis[j].append(c);clear(j)
  stage+=1;rows.append((step,'—','Press L','—','—',f'Stock round {stage}; {5-stage} left'));checks.append((step,stage,len(removed)//13,[col[-1] if col else None for col in vis]));balance();continue
 i,j=int(x[1])-1,int(x[2])-1;idx=x.index('on');cards=x[3:idx];target=x[idx+1];assert i!=j and cards and vis[i][-len(cards):]==cards,(step,vis[i],cards)
 assert same_run(cards),(step,cards);assert (not vis[j] and target=='empty') or (vis[j] and vis[j][-1]==target and rank(target)==rank(cards[0])+1),(step,vis[j],cards,target)
 del vis[i][-len(cards):];vis[j].extend(cards);r1,c1=clear(i);r2,c2=clear(j);rev=r1+r2;completed=c1+c2;assert ('reveal' in x)==bool(r1),(step,x,r1);assert not r1 or x[x.index('reveal')+1]==r1[0];assert ('REMOVED' in x)==bool(completed),(step,x,completed)
 notes=[]
 if r1:notes.append('C'+str(i+1)+' reveals '+fmtseq(r1))
 if r2:notes.append('C'+str(j+1)+' reveals '+fmtseq(r2))
 for s in completed:notes.append('COMPLETE '+dict(zip(suits,'♣♦♥♠'))[s]+f' ({len(removed)//13}/8)')
 rows.append((step,'C'+str(i+1),fmtseq(cards),'C'+str(j+1),'Empty' if target=='empty' else fmt(target),'; '.join(notes) or '—'));balance()
assert stage==5 and len(removed)==104 and all(not c for c in vis+hidden)
print(f'PASS: {len(rows)} actions, {len(rows)-stage} transfers, {stage} deals, {len(removed)//13} suits, {len(removed)} removed')
print('CHECKPOINTS',[(a,b,c,[fmt(i) if i else 'empty' for i in d]) for a,b,c,d in checks]);print('COMPLETIONS',[r for r in rows if 'COMPLETE' in r[-1]])
