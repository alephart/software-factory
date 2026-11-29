#!/usr/bin/env python3
"""Línea base DORA aproximada desde GitHub (PRs fusionados a la rama de producción).

Uso: python3 medir-dora.py <owner/repo> <rama-prod> <desde AAAA-MM-DD> <hasta AAAA-MM-DD>
Necesita `gh` autenticado con lectura del repo. Escribe un CSV por PR en la salida estándar de error
y un resumen en la estándar.

Por qué aproximada: sin la API de despliegues de Railway ni Sentry, un "cambio a producción" es un PR
fusionado a la rama de producción (Railway despliega con Wait for CI desde el 07/11) y una "falla" es un
PR de hotfix o fix fusionado directo a esa rama. Ver vault/03-modelo/dora-cc-y-agenttia.md.
"""
import json, subprocess, sys, statistics
from datetime import datetime

BOOKKEEPING_HEADS = ('changeset-release/', 'release/')  # bump de versión: no es un cambio de código
STAGING_HEAD = 'cc-stage'
FIX_PREFIXES = ('hotfix/', 'fix/')

def gh(path):
    out = subprocess.run(['gh', 'api', '--paginate', path], capture_output=True, text=True, check=True).stdout
    return json.loads(out.replace('][', ','))

def ts(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))

def classify(head):
    if head.startswith(BOOKKEEPING_HEADS): return 'version'
    if head == STAGING_HEAD: return 'release'
    if head.startswith(FIX_PREFIXES): return 'fix'
    return 'otro'

def main(repo, base, since, until):
    lo, hi = ts(since + 'T00:00:00Z'), ts(until + 'T23:59:59Z')
    prs = [p for p in gh(f'repos/{repo}/pulls?state=closed&base={base}&per_page=100')
           if p['merged_at'] and lo <= ts(p['merged_at']) <= hi]
    rows = []
    for p in sorted(prs, key=lambda p: p['merged_at']):
        kind = classify(p['head']['ref'])
        if kind == 'version': continue
        commits = gh(f"repos/{repo}/pulls/{p['number']}/commits?per_page=100")
        first = min(ts(c['commit']['author']['date']) for c in commits) if commits else ts(p['created_at'])
        lead_h = (ts(p['merged_at']) - first).total_seconds() / 3600
        rows.append((p['number'], p['merged_at'][:10], kind, round(lead_h, 1), p['title']))
    print('pr,fecha,tipo,lead_time_h,titulo', file=sys.stderr)
    for r in rows: print(','.join(str(x).replace(',', ';') for x in r), file=sys.stderr)
    days = (hi - lo).days + 1
    changes = [r for r in rows if r[2] in ('release', 'fix', 'otro')]
    fixes = [r for r in rows if r[2] == 'fix']
    deploy_days = sorted({r[1] for r in changes})
    leads = [r[3] for r in changes]
    print(f'repo={repo} rama={base} ventana={since}..{until} ({days} días)')
    print(f'cambios a producción: {len(changes)} (releases {sum(r[2]=="release" for r in rows)}, '
          f'fixes directos {len(fixes)}, otros {sum(r[2]=="otro" for r in rows)})')
    print(f'días con despliegue: {len(deploy_days)} → {len(changes) / (days / 7):.2f} cambios/semana')
    if leads:
        print(f'lead time primer commit → merge (h): mediana {statistics.median(leads):.1f}, '
              f'p75 {statistics.quantiles(leads, n=4)[2] if len(leads) > 1 else leads[0]:.1f}')
    if changes:
        print(f'tasa de fallos (fixes directos / cambios, cota superior): {100 * len(fixes) / len(changes):.0f}%')

if __name__ == '__main__':
    if len(sys.argv) != 5: sys.exit(__doc__)
    main(*sys.argv[1:])
