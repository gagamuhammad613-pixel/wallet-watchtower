#!/usr/bin/env python3
"""Wallet Watchtower: monitor EVM wallet balances and risk signals."""
import argparse, json, time, urllib.request
from pathlib import Path
CHAINS={"eth":{"rpcs":["https://ethereum.publicnode.com","https://rpc.ankr.com/eth"],"symbol":"ETH","explorer":"https://etherscan.io/address/"},"base":{"rpcs":["https://base.publicnode.com","https://mainnet.base.org"],"symbol":"ETH","explorer":"https://basescan.org/address/"},"arb":{"rpcs":["https://arbitrum-one.publicnode.com","https://arb1.arbitrum.io/rpc"],"symbol":"ETH","explorer":"https://arbiscan.io/address/"},"polygon":{"rpcs":["https://polygon-bor.publicnode.com","https://polygon-rpc.com"],"symbol":"POL","explorer":"https://polygonscan.com/address/"}}
def rpc(url,method,params):
    data=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode(); req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json","User-Agent":"wallet-watchtower/1.0"})
    with urllib.request.urlopen(req,timeout=15) as r: out=json.loads(r.read())
    if 'error' in out: raise RuntimeError(out['error'])
    return out['result']
def rpc_any(urls,method,params):
    last=None
    for url in urls:
        try: return rpc(url,method,params)
        except Exception as e: last=e
    raise RuntimeError(f"All RPC endpoints failed: {last}")
def wei_to_eth(x): return int(x,16)/1e18
def risk(balance,nonce):
    score=0; flags=[]
    if balance<0.0005: score+=35; flags.append('dust balance')
    if nonce==0: score+=20; flags.append('unused wallet')
    if balance>1: score+=10; flags.append('high value - monitor approvals')
    return ('LOW' if score<25 else 'MEDIUM' if score<50 else 'HIGH'), flags
def scan(addresses,chain):
    cfg=CHAINS[chain]; rows=[]
    for a in addresses:
        bal=wei_to_eth(rpc_any(cfg['rpcs'],'eth_getBalance',[a,'latest'])); nonce=int(rpc_any(cfg['rpcs'],'eth_getTransactionCount',[a,'latest']),16); level,flags=risk(bal,nonce)
        rows.append({"address":a,"balance":bal,"symbol":cfg['symbol'],"nonce":nonce,"risk":level,"flags":flags,"explorer":cfg['explorer']+a})
    return rows
def print_table(rows):
    print("\n🛡️  Wallet Watchtower"); print("-"*104); print(f"{'Address':44} {'Balance':>14} {'Nonce':>7} {'Risk':>8}  Flags"); print("-"*104)
    for r in rows: print(f"{r['address'][:42]:44} {r['balance']:>10.6f} {r['symbol']:<3} {r['nonce']:>7} {r['risk']:>8}  {', '.join(r['flags']) or '-'}")
def load_addresses(args):
    add=[]
    if args.file:
        for line in Path(args.file).read_text().splitlines():
            line=line.strip()
            if line and not line.startswith('#'): add.append(line.split()[0])
    return add+args.addresses
def main():
    ap=argparse.ArgumentParser(description='Monitor EVM wallet balances and simple risk signals.'); ap.add_argument('addresses',nargs='*'); ap.add_argument('-f','--file'); ap.add_argument('--chain',choices=CHAINS,default='base'); ap.add_argument('--json',action='store_true'); ap.add_argument('--watch',type=int,default=0)
    args=ap.parse_args(); addresses=load_addresses(args)
    if not addresses: raise SystemExit('Provide addresses or --file wallets.txt')
    while True:
        rows=scan(addresses,args.chain); print(json.dumps(rows,indent=2) if args.json else '',end='') if args.json else print_table(rows)
        if not args.watch: break
        time.sleep(args.watch)
if __name__=='__main__': main()
