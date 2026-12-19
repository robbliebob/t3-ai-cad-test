#!/usr/bin/env python3
"""Offline index lint; DOES NOT verify URLs or CAD downloads."""
import csv, pathlib, sys, urllib.parse, collections
ROOT=pathlib.Path(__file__).resolve().parents[1]
PATH=ROOT/'02-CAD-LIBRARY/component-index.csv'
NEEDED={'category','manufacturer','product_family','official_url','status','cad_downloaded','notes'}
ALLOWED={'SOURCE_ONLY','CAD_LINK_VERIFIED','CAD_DOWNLOADED','CAD_IMPORTED','VALIDATED'}
def run():
 errors=[]; warnings=[]
 with PATH.open(newline='',encoding='utf-8-sig') as f:
  reader=csv.DictReader(f); cols=set(reader.fieldnames or []); rows=list(reader)
 if not NEEDED.issubset(cols): errors.append('Missing columns: '+str(sorted(NEEDED-cols)))
 urls=collections.defaultdict(list)
 for i,r in enumerate(rows,2):
  u=r.get('official_url','').strip(); p=urllib.parse.urlparse(u)
  if p.scheme!='https' or not p.netloc: errors.append(f'row {i}: invalid HTTPS URL: {u}')
  if not r.get('product_family','').strip(): errors.append(f'row {i}: empty product family')
  if r.get('status') not in ALLOWED: errors.append(f'row {i}: unsupported status {r.get("status")}')
  if r.get('cad_downloaded') not in {'YES','NO'}: errors.append(f'row {i}: cad_downloaded must be YES/NO')
  if r.get('status')=='SOURCE_ONLY' and r.get('cad_downloaded')=='YES': errors.append(f'row {i}: contradictory source-only CAD flag')
  urls[u.lower().rstrip('/')].append(i)
 for u,ids in urls.items():
  if len(ids)>1: warnings.append(f'Duplicate product URL in rows {ids}: {u}')
 print(f'Index: {len(rows)} rows; {len(urls)} unique URLs; {len(errors)} errors; {len(warnings)} warnings')
 for w in warnings: print('WARNING:',w)
 for e in errors: print('ERROR:',e)
 print('Note: URL reachability, actual CAD files, licenses and specs NOT verified by this check.')
 return 1 if errors else 0
if __name__=='__main__': sys.exit(run())
